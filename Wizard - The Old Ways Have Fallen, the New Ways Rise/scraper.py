#!/usr/bin/env python3
"""
Scraper for 《巫師：舊法已滅，新法崛起》 (Wizard: The Old Ways Have Fallen, the New Ways Rise)
Source: https://69shuba.tw/book/409688/ | https://69shuba.tw/indexlist/409688/

Zero-dependency Python 3 scraper featuring:
1. Bounded HTTP reads & gzip decompression (5 MB hard cap) + thread-safe rate limiting (~3-4 req/sec).
2. Local disk caching in `.cache/pages/` so re-runs only fetch missing pages.
3. Safe AST-evaluated inline payload decoders (zero `eval()`) for 69shuba.tw's
   custom-alphabet index table and chapter JSON container.
4. Removal of `<div class="reader-ad">`, `<script>`, HTML entities, and residual markup.
5. Transient unnumbered leave-slip filtering (`請假條`) while keeping all numbered chapters
   (`001_Chapter_001.md` .. `343_Chapter_343.md`) and substantive author notes.
6. Multi-page `(1 / N)` chapter stitching if any chapter spans more than one page.
"""

from __future__ import annotations

import ast
import base64
import concurrent.futures
import gzip
import html
import io
import json
import re
import sys
import threading
import time
import urllib.error
import urllib.request
from pathlib import Path
from typing import NamedTuple

BASE_ORIGIN = "https://69shuba.tw"
BOOK_ID = "409688"
BOOK_URL = f"{BASE_ORIGIN}/book/{BOOK_ID}/"
INDEX_URL_TEMPLATE = f"{BASE_ORIGIN}/indexlist/{BOOK_ID}/"
USER_AGENT = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/131.0.0.0 Safari/537.36"
)

MAX_RESPONSE_BYTES = 5 * 1024 * 1024  # 5 MB hard cap
MAX_WORKERS = 4
MIN_REQUEST_INTERVAL_SEC = 0.28  # ~3.5 req/sec max across all threads

_rate_limit_lock = threading.Lock()
_last_request_ts = 0.0

ROOT_DIR = Path(__file__).resolve().parent
CACHE_DIR = ROOT_DIR / ".cache" / "pages"
RAW_CHAPTERS_DIR = ROOT_DIR / "raw_chapters"

CHAPTER_NUM_RE = re.compile(r"^第\s*(\d+)\s*章(?:\s+(.*))?$")
TITLE_PAGE_SUFFIX_RE = re.compile(r"\s*[（(]\s*(\d+)\s*/\s*(\d+)\s*[）)]\s*$")
LEAVE_SLIP_RE = re.compile(r"(?:請假條|请假条|請假一天|请假一天|^請假$|^请假$|臨時請假|临时请假|補更說明|斷更說明)")
SCRIPT_BLOCK_RE = re.compile(r"<script\b[^>]*>.*?</script>", re.DOTALL | re.IGNORECASE)
READER_AD_RE = re.compile(
    r'<div\b[^>]*class=["\'][^"\']*reader-ad[^"\']*["\'][^>]*>.*?</div>',
    re.DOTALL | re.IGNORECASE,
)
PARAGRAPH_RE = re.compile(r"<p\b[^>]*>(.*?)</p>", re.DOTALL | re.IGNORECASE)
ANY_HTML_TAG_RE = re.compile(r"<[^>]+>")


class ClassifiedChapter(NamedTuple):
    chapter_id: str
    url: str
    filename: str
    chapter_num: int | None
    title_zh: str


def _safe_eval_int_expr(expr: str) -> int:
    """Safely evaluate simple integer arithmetic expressions (`+`, `-`, `^`) without `eval()`."""
    tree = ast.parse(expr.strip(), mode="eval")

    def _walk(node: ast.AST) -> int:
        if isinstance(node, ast.Expression):
            return _walk(node.body)
        if isinstance(node, ast.Constant) and isinstance(node.value, int) and not isinstance(node.value, bool):
            return node.value
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.USub):
            return -_walk(node.operand)
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.UAdd):
            return +_walk(node.operand)
        if isinstance(node, ast.BinOp):
            left = _walk(node.left)
            right = _walk(node.right)
            if isinstance(node.op, ast.Add):
                return left + right
            if isinstance(node.op, ast.Sub):
                return left - right
            if isinstance(node.op, ast.BitXor):
                return left ^ right
        raise ValueError(f"Unsupported expression in key array: {expr!r}")

    return _walk(tree)


def _parse_int_key_array(raw_list: str) -> list[int]:
    return [_safe_eval_int_expr(part) for part in raw_list.split(",") if part.strip()]


def _extract_js_string_array(text: str) -> list[str]:
    items = re.findall(r'"([^"\\]*(?:\\.[^"\\]*)*)"|\'([^\'\\]*(?:\\.[^\'\\]*)*)\'', text)
    return [a if a != "" else b for a, b in items]


def _decode_custom_b64(data: str, alphabet: str) -> bytes:
    out = bytearray()
    idx = 0
    length = len(data)
    while idx + 3 < length:
        a = alphabet.index(data[idx])
        b = alphabet.index(data[idx + 1])
        c_ch = data[idx + 2]
        d_ch = data[idx + 3]
        ci = -1 if c_ch == "=" else alphabet.index(c_ch)
        di = -1 if d_ch == "=" else alphabet.index(d_ch)
        n = (a << 18) | (b << 12) | ((0 if ci < 0 else ci) << 6) | (0 if di < 0 else di)
        out.append((n >> 16) & 255)
        if ci >= 0:
            out.append((n >> 8) & 255)
        if di >= 0:
            out.append(n & 255)
        idx += 4
    return bytes(out)


def _parse_base36(value: str) -> int:
    return int(value.strip(), 36)


def _clean_text_fragment(fragment: str) -> str:
    text = re.sub(r"<br\s*/?>", "\n", fragment, flags=re.IGNORECASE)
    text = ANY_HTML_TAG_RE.sub("", text)
    text = html.unescape(text)
    # Strip any angle-bracket remnants after unescaping
    text = ANY_HTML_TAG_RE.sub("", text)
    text = text.replace("\xa0", " ").replace("\u3000", "")
    lines = [re.sub(r"[ \t]+", " ", ln).strip() for ln in text.splitlines()]
    return "\n".join(ln for ln in lines if ln)


def _strip_reader_ads(raw_html: str) -> str:
    cleaned = SCRIPT_BLOCK_RE.sub("", raw_html)
    # Remove nested reader-ad blocks safely
    prev = None
    while prev != cleaned:
        prev = cleaned
        cleaned = READER_AD_RE.sub("", cleaned)
    return cleaned


def parse_synopsis(book_html: str) -> tuple[str, str, list[str]]:
    """Extract (title_zh, author_zh, synopsis_paragraphs) from `/book/{id}/`."""
    title_m = re.search(r'<meta\s+property=["\']og:title["\']\s+content=["\']([^"\']+)["\']', book_html)
    title_zh = html.unescape(title_m.group(1)).strip() if title_m else ""

    author_m = re.search(r'<meta\s+property=["\']og:novel:author["\']\s+content=["\']([^"\']+)["\']', book_html)
    author_zh = html.unescape(author_m.group(1)).strip() if author_m else ""

    intro_m = re.search(r'<div\s+class=["\']intro["\'][^>]*>(.*?)</div>', book_html, re.DOTALL | re.IGNORECASE)
    paragraphs: list[str] = []
    if intro_m:
        intro_html = intro_m.group(1)
        p_matches = PARAGRAPH_RE.findall(intro_html) or [intro_html]
        for pm in p_matches:
            cleaned = _clean_text_fragment(pm)
            for line in cleaned.splitlines():
                if line:
                    paragraphs.append(line)

    if not paragraphs:
        desc_m = re.search(r'<meta\s+property=["\']og:description["\']\s+content=["\']([^"\']+)["\']', book_html)
        if desc_m:
            cleaned = _clean_text_fragment(desc_m.group(1))
            paragraphs = [ln for ln in cleaned.splitlines() if ln]

    return title_zh, author_zh, paragraphs


def _decode_variant_a_custom_b64(encoded_payload: str, after_script: str) -> bytes | None:
    """Variant A: custom 64-char alphabet base64 + reversed XOR with key array."""
    alpha_m = re.search(
        r'var\s+_[a-z0-9]+\s*=\s*"([^"]+)"\s*\+\s*"([^"]+)"\s*,\s*_[a-z0-9]+\s*=\s*\[([^\]]+)\]',
        after_script,
        re.IGNORECASE,
    )
    if alpha_m:
        alphabet = alpha_m.group(1) + alpha_m.group(2)
        key = _parse_int_key_array(alpha_m.group(3))
    else:
        alpha_m2 = re.search(
            r'var\s+_[a-z0-9]+\s*=\s*"([A-Za-z0-9+/]{64})"\s*,\s*_[a-z0-9]+\s*=\s*\[([^\]]+)\]',
            after_script,
            re.IGNORECASE,
        )
        if not alpha_m2:
            return None
        alphabet = alpha_m2.group(1)
        key = _parse_int_key_array(alpha_m2.group(2))

    xor_params_m = re.search(r"\(\s*_[a-z0-9]+\s*\*\s*(\d+)\s*\+\s*(\d+)\s*\)\s*&\s*255", after_script, re.IGNORECASE)
    step = int(xor_params_m.group(1)) if xor_params_m else 7
    offset = int(xor_params_m.group(2)) if xor_params_m else 13

    raw_bytes = _decode_custom_b64(encoded_payload, alphabet)
    decoded_bytes = bytearray(len(raw_bytes))
    for i in range(len(raw_bytes)):
        b = raw_bytes[len(raw_bytes) - 1 - i]
        decoded_bytes[i] = b ^ key[i % len(key)] ^ ((i * step + offset) & 255)
    return bytes(decoded_bytes)


def _decode_variant_b_lcg(encoded_payload: str, after_script: str) -> bytes | None:
    """Variant B: standard base64 + LCG PRNG XOR + byte subtraction."""
    lcg_m = re.search(
        r'atob\(\s*_[a-z0-9]+\s*\)\s*,\s*_[a-z0-9]+\s*=\s*(\d+)\s*>>>\s*0.*?Math\.imul\(\s*_[a-z0-9]+\s*,\s*(\d+)\s*\).*?\+\s*(\d+)\s*\)\s*>>>\s*0.*?\^\s*\(\(\s*_[a-z0-9]+\s*>>>\s*16\s*\)\s*&\s*255\s*\)\s*\)\s*-\s*(\d+)\s*\+\s*256',
        after_script,
        re.DOTALL | re.IGNORECASE,
    )
    if not lcg_m:
        return None
    state = int(lcg_m.group(1)) & 0xFFFFFFFF
    mul = int(lcg_m.group(2))
    inc = int(lcg_m.group(3))
    sub = int(lcg_m.group(4))

    raw_bytes = base64.b64decode(encoded_payload)
    out = bytearray(len(raw_bytes))
    for i, ct in enumerate(raw_bytes):
        state = (state * mul + inc) & 0xFFFFFFFF
        out[i] = ((ct ^ ((state >> 16) & 255)) - sub + 256) & 255
    return bytes(out)


def _decode_variant_c_cbc_xor(encoded_payload: str, after_script: str) -> bytes | None:
    """Variant C: standard base64 + rolling ciphertext XOR with key array + seed."""
    key_m = re.search(
        r'\[([^\]]+)\]\s*,\s*_[a-z0-9]+\s*=\s*atob\(\s*_[a-z0-9]+\s*\)\s*,\s*_[a-z0-9]+\s*=\s*(\d+)',
        after_script,
        re.IGNORECASE,
    )
    if not key_m:
        return None
    key = _parse_int_key_array(key_m.group(1))
    seed = int(key_m.group(2))

    step_m = re.search(
        r"\(\s*_[a-z0-9]+\s*\*\s*(\d+)\s*\+\s*_[a-z0-9]+\s*\)\s*&\s*255",
        after_script,
        re.IGNORECASE,
    )
    step = int(step_m.group(1)) if step_m else 10

    raw_bytes = base64.b64decode(encoded_payload)
    out = bytearray(len(raw_bytes))
    prev = seed
    for i, ct in enumerate(raw_bytes):
        out[i] = ct ^ key[i % len(key)] ^ ((i * step + prev) & 255)
        prev = ct
    return bytes(out)


def _decode_variant_d_rev_b64_rot(encoded_payload: str, after_script: str) -> bytes | None:
    """Variant D: reversed standard base64 + bit-rotate right + XOR key array."""
    rot_m = re.search(
        r'\[([^\]]+)\]\s*,\s*_[a-z0-9]+\s*=\s*atob\(\s*_[a-z0-9]+\.split\([\'"][\'"]\)\.reverse\(\)\.join\([\'"][\'"]\)\s*\).*?>>>\s*(\d+)\s*\)\s*\|\s*\(\s*_[a-z0-9]+\s*<<\s*(\d+)\s*\)\s*\)\s*&\s*255',
        after_script,
        re.DOTALL | re.IGNORECASE,
    )
    if not rot_m:
        return None
    key = _parse_int_key_array(rot_m.group(1))
    rshift = int(rot_m.group(2))
    lshift = int(rot_m.group(3))

    raw_bytes = base64.b64decode(encoded_payload[::-1])
    out = bytearray(len(raw_bytes))
    for i, b in enumerate(raw_bytes):
        rot = ((b >> rshift) | (b << lshift)) & 255
        out[i] = rot ^ key[i % len(key)]
    return bytes(out)


def _decode_variant_e_rc4(encoded_payload: str, after_script: str) -> bytes | None:
    """Variant E: standard base64 + textbook RC4 with integer key array."""
    rc4_m = re.search(
        r'\[([^\]]+)\]\s*,\s*_[a-z0-9]+\s*=\s*atob\(\s*_[a-z0-9]+\s*\)\s*,\s*_[a-z0-9]+\s*=\s*\[\].*?<\s*256\s*;.*?&\s*255',
        after_script,
        re.DOTALL | re.IGNORECASE,
    )
    if not rc4_m:
        return None
    key = _parse_int_key_array(rc4_m.group(1))
    s = list(range(256))
    j = 0
    for i in range(256):
        j = (j + s[i] + key[i % len(key)]) & 255
        s[i], s[j] = s[j], s[i]

    raw_bytes = base64.b64decode(encoded_payload)
    out = bytearray(len(raw_bytes))
    i_idx = 0
    j = 0
    for k, ct in enumerate(raw_bytes):
        i_idx = (i_idx + 1) & 255
        j = (j + s[i_idx]) & 255
        s[i_idx], s[j] = s[j], s[i_idx]
        out[k] = ct ^ s[(s[i_idx] + s[j]) & 255]
    return bytes(out)


def _decode_inline_payload(encoded_payload: str, after_script: str) -> bytes:
    """Try each known lightweight JS inline payload decoder in turn."""
    for decoder in (
        _decode_variant_a_custom_b64,
        _decode_variant_b_lcg,
        _decode_variant_e_rc4,
        _decode_variant_c_cbc_xor,
        _decode_variant_d_rev_b64_rot,
    ):
        result = decoder(encoded_payload, after_script)
        if result is not None:
            return result
    fn_m = re.search(r"var\s+_[a-z0-9]+=function\([^)]*\)\{.*?\};", after_script, re.DOTALL)
    snippet = fn_m.group(0)[:260] if fn_m else after_script[:260]
    raise ValueError(f"Unsupported inline JS payload encoding format on 69shuba.tw: {snippet!r}")


def parse_index_page(index_html: str, base_origin: str = BASE_ORIGIN) -> list[tuple[str, str, str]]:
    """
    Parse one `/indexlist/{book_id}/[page/]` HTML document into ordered
    `(chapter_id, absolute_url, title_zh)` tuples.
    """
    ul_m = re.search(r'<ul\b[^>]*class=["\'][^"\']*last9[^"\']*["\'][^>]*>', index_html, re.IGNORECASE)
    if not ul_m:
        raise ValueError("Could not find <ul class='last9'> on index page")

    ul_tag = ul_m.group(0)
    data_attr_m = re.search(r'\b(data-[a-z0-9_-]+)=["\']([^"\']+)["\']', ul_tag, re.IGNORECASE)
    if not data_attr_m:
        raise ValueError("Could not find data-* attribute on <ul class='last9'>")
    data_attr_name, data_prefix = data_attr_m.group(1), data_attr_m.group(2)

    # Extract displayed chapter titles inside <ul class="last9"> (skipping li.title)
    ul_body_m = re.search(
        r'<ul\b[^>]*class=["\'][^"\']*last9[^"\']*["\'][^>]*>(.*?)</ul>',
        index_html,
        re.DOTALL | re.IGNORECASE,
    )
    if not ul_body_m:
        raise ValueError("Could not extract inner HTML of <ul class='last9'>")
    titles = [
        _clean_text_fragment(t)
        for t in re.findall(
            r'<span\b[^>]*class=["\'][^"\']*ch-item[^"\']*["\'][^>]*>(.*?)</span>',
            ul_body_m.group(1),
            re.DOTALL | re.IGNORECASE,
        )
    ]

    # Locate the matching inline script block referencing the data attribute
    script_m = re.search(
        rf'getAttribute\(\s*["\']{re.escape(data_attr_name)}["\']\s*\)\s*\|\|\s*[\'"]{{2}}\s*\)\s*\+\s*\[(.*?)\]\.join\(',
        index_html,
        re.DOTALL,
    )
    if not script_m:
        raise ValueError(f"Could not find inline script payload referencing {data_attr_name}")
    encoded_payload = data_prefix + "".join(_extract_js_string_array(script_m.group(1)))

    after_script = index_html[script_m.start() :]
    decoded_bytes = _decode_inline_payload(encoded_payload, after_script)

    lines = decoded_bytes.decode("utf-8", errors="replace").split("\n")
    if len(lines) < 4:
        raise ValueError(f"Unexpected index payload format ({len(lines)} lines)")

    mode, prefix, suffix, ids_str = lines[0], lines[1], lines[2], lines[3]
    chapter_ids: list[str] = []
    if mode == "1":
        parts = [p for p in ids_str.split(",") if p.strip()]
        acc = 0
        for i, part in enumerate(parts):
            val = _parse_base36(part)
            acc = val if i == 0 else acc + val
            chapter_ids.append(str(acc))
    else:
        chapter_ids = [p.strip() for p in ids_str.split("\t") if p.strip()]

    if len(chapter_ids) != len(titles):
        raise ValueError(f"Mismatch between decoded chapter IDs ({len(chapter_ids)}) and titles ({len(titles)})")

    origin = base_origin.rstrip("/")
    results: list[tuple[str, str, str]] = []
    for cid, title in zip(chapter_ids, titles):
        rel_url = f"{prefix}{cid}{suffix}"
        full_url = rel_url if rel_url.startswith(("http://", "https://")) else f"{origin}{rel_url}"
        results.append((cid, full_url, title))
    return results


def parse_index_total_pages(index_html: str) -> int:
    """Return total number of index pages from `<select id='indexselect-top'>`."""
    sel_m = re.search(r'<select\b[^>]*id=["\']indexselect-top["\'][^>]*>(.*?)</select>', index_html, re.DOTALL | re.IGNORECASE)
    if not sel_m:
        return 1
    options = re.findall(r"<option\b[^>]*>", sel_m.group(1), re.IGNORECASE)
    return max(1, len(options))


def classify_entries(raw_entries: list[tuple[str, str, str]]) -> list[ClassifiedChapter]:
    """
    Map raw `(chapter_id, url, title_zh)` index entries into unique output filenames:
    - Numbered story chapters (`第X章 ...`) -> `{X:03d}_Chapter_{X:03d}.md`
    - Transient unnumbered leave slips (`請假條`) -> skipped
    - Substantive unnumbered author notes -> `999_Author_Note.md` (or `999_Author_Note_2.md`)
    """
    classified: list[ClassifiedChapter] = []
    used_filenames: set[str] = set()
    note_counter = 0

    for cid, url, title in raw_entries:
        clean_title = title.strip()
        m_ch = CHAPTER_NUM_RE.match(clean_title)
        if m_ch:
            num = int(m_ch.group(1))
            base = f"{num:03d}_Chapter_{num:03d}"
            filename = f"{base}.md"
            dup = 2
            while filename in used_filenames:
                filename = f"{base}_{dup}.md"
                dup += 1
            used_filenames.add(filename)
            classified.append(ClassifiedChapter(cid, url, filename, num, clean_title))
            continue

        # Skip transient unnumbered leave slips
        if LEAVE_SLIP_RE.search(clean_title):
            continue

        note_counter += 1
        filename = "999_Author_Note.md" if note_counter == 1 else f"999_Author_Note_{note_counter}.md"
        while filename in used_filenames:
            note_counter += 1
            filename = f"999_Author_Note_{note_counter}.md"
        used_filenames.add(filename)
        classified.append(ClassifiedChapter(cid, url, filename, None, clean_title))

    return classified


def parse_chapter_html(chapter_html: str) -> tuple[str, list[str], str, str, tuple[int, int]]:
    """
    Parse a chapter page on `69shuba.tw` into:
    `(clean_title_zh, paragraphs, prev_url, next_url, (curr_page, total_pages))`.
    """
    title_m = re.search(r'<h1\b[^>]*id=["\']nr_title["\'][^>]*>(.*?)</h1>', chapter_html, re.DOTALL | re.IGNORECASE)
    raw_title = _clean_text_fragment(title_m.group(1)) if title_m else ""
    page_info = (1, 1)
    pm = TITLE_PAGE_SUFFIX_RE.search(raw_title)
    if pm:
        page_info = (int(pm.group(1)), int(pm.group(2)))
        clean_title = raw_title[: pm.start()].strip()
    else:
        clean_title = raw_title

    nr1_m = re.search(r'<div\b[^>]*id=["\']nr1["\'][^>]*>(.*?)</div>', chapter_html, re.DOTALL | re.IGNORECASE)
    if not nr1_m:
        raise ValueError("Could not find <div id='nr1'> in chapter HTML")

    nr1_inner = nr1_m.group(1)
    payload_div_m = re.search(r'<div\b[^>]*\b(data-[a-z0-9_-]+)=["\']([^"\']+)["\']', nr1_inner, re.IGNORECASE)

    prev_url = ""
    next_url = ""
    body_html = ""

    if payload_div_m:
        data_attr_name, data_prefix = payload_div_m.group(1), payload_div_m.group(2)
        script_m = re.search(
            rf'getAttribute\(\s*["\']{re.escape(data_attr_name)}["\']\s*\)\s*\|\|\s*[\'"]{{2}}\s*\)\s*\+\s*\[(.*?)\]\.join\(',
            chapter_html,
            re.DOTALL,
        )
        if not script_m:
            raise ValueError(f"Could not locate inline payload script for {data_attr_name}")
        encoded_b64 = data_prefix + "".join(_extract_js_string_array(script_m.group(1)))

        after_script = chapter_html[script_m.start() :]
        decoded = _decode_inline_payload(encoded_b64, after_script)
        payload = json.loads(decoded.decode("utf-8"))
        chunks = payload.get("c") or []
        order = payload.get("o") or []
        body_html = "".join(str(chunks[idx]) for idx in order if 0 <= idx < len(chunks))
        prev_url = str(payload.get("p") or "")
        next_url = str(payload.get("n") or "")
    else:
        body_html = nr1_inner

    body_html = _strip_reader_ads(body_html)
    paragraphs: list[str] = []
    for raw_p in PARAGRAPH_RE.findall(body_html):
        cleaned = _clean_text_fragment(raw_p)
        for line in cleaned.splitlines():
            if line:
                paragraphs.append(line)

    return clean_title, paragraphs, prev_url, next_url, page_info


def _throttle_network_request() -> None:
    global _last_request_ts
    with _rate_limit_lock:
        now = time.monotonic()
        elapsed = now - _last_request_ts
        if elapsed < MIN_REQUEST_INTERVAL_SEC:
            time.sleep(MIN_REQUEST_INTERVAL_SEC - elapsed)
        _last_request_ts = time.monotonic()


def _read_bounded(stream: io.BufferedReader | gzip.GzipFile, max_bytes: int) -> bytes:
    data = stream.read(max_bytes + 1)
    if len(data) > max_bytes:
        raise ValueError(f"Response exceeded maximum allowed size of {max_bytes:,} bytes")
    return data


def fetch_url(url: str, referer: str = BOOK_URL, retries: int = 4, timeout: float = 20.0) -> str:
    last_err: Exception | None = None
    for attempt in range(1, retries + 1):
        try:
            _throttle_network_request()
            req = urllib.request.Request(
                url,
                headers={
                    "User-Agent": USER_AGENT,
                    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
                    "Accept-Language": "zh-TW,zh;q=0.9,en;q=0.8",
                    "Accept-Encoding": "gzip",
                    "Referer": referer,
                },
            )
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                raw_bytes = _read_bounded(resp, MAX_RESPONSE_BYTES)
                if resp.headers.get("Content-Encoding", "").lower() == "gzip":
                    with gzip.GzipFile(fileobj=io.BytesIO(raw_bytes)) as gz:
                        raw_bytes = _read_bounded(gz, MAX_RESPONSE_BYTES)
                return raw_bytes.decode("utf-8", errors="replace")
        except Exception as exc:
            last_err = exc
            time.sleep(1.2 * (2 ** (attempt - 1)))
    raise RuntimeError(f"Failed to fetch {url} after {retries} attempts: {last_err}")


def fetch_cached(cache_name: str, url: str, referer: str = BOOK_URL) -> str:
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    cache_path = CACHE_DIR / cache_name
    if cache_path.exists() and cache_path.stat().st_size > 500:
        return cache_path.read_text(encoding="utf-8")
    text = fetch_url(url, referer=referer)
    cache_path.write_text(text, encoding="utf-8")
    return text


def fetch_full_chapter(entry: ClassifiedChapter) -> tuple[ClassifiedChapter, str, list[str]]:
    first_html = fetch_cached(f"ch_{entry.chapter_id}_p1.html", entry.url, referer=INDEX_URL_TEMPLATE)
    title_zh, paragraphs, _, next_url, (curr_page, total_pages) = parse_chapter_html(first_html)
    all_paragraphs = list(paragraphs)

    # Stitch multi-page chapters if any chapter spans > 1 page
    page_num = curr_page
    curr_next = next_url
    while page_num < total_pages and curr_next:
        page_num += 1
        full_next = curr_next if curr_next.startswith(("http://", "https://")) else f"{BASE_ORIGIN}{curr_next}"
        sub_html = fetch_cached(f"ch_{entry.chapter_id}_p{page_num}.html", full_next, referer=entry.url)
        _, sub_paras, _, curr_next, _ = parse_chapter_html(sub_html)
        all_paragraphs.extend(sub_paras)

    return entry, (title_zh or entry.title_zh), all_paragraphs


def write_raw_markdown(path: Path, title_zh: str, paragraphs: list[str]) -> None:
    lines = [f"# {title_zh}", ""]
    for p in paragraphs:
        lines.append(p)
        lines.append("")
    path.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")


def main() -> int:
    RAW_CHAPTERS_DIR.mkdir(parents=True, exist_ok=True)
    CACHE_DIR.mkdir(parents=True, exist_ok=True)

    print(f"[1/4] Fetching book overview: {BOOK_URL}")
    book_html = fetch_cached("book.html", BOOK_URL, referer=BASE_ORIGIN)
    title_zh, author_zh, synopsis_paras = parse_synopsis(book_html)
    write_raw_markdown(RAW_CHAPTERS_DIR / "000_Synopsis.md", f"簡介 — {title_zh}", synopsis_paras)
    print(f"      Saved 000_Synopsis.md ({title_zh} by {author_zh})")

    print(f"[2/4] Fetching paginated chapter index...")
    idx1_html = fetch_cached("index_01.html", INDEX_URL_TEMPLATE, referer=BOOK_URL)
    total_idx_pages = parse_index_total_pages(idx1_html)
    raw_entries = parse_index_page(idx1_html, BASE_ORIGIN)
    for page_num in range(2, total_idx_pages + 1):
        idx_url = f"{INDEX_URL_TEMPLATE}{page_num}/"
        page_html = fetch_cached(f"index_{page_num:02d}.html", idx_url, referer=INDEX_URL_TEMPLATE)
        raw_entries.extend(parse_index_page(page_html, BASE_ORIGIN))

    classified = classify_entries(raw_entries)
    print(f"      Parsed {len(raw_entries)} total entries across {total_idx_pages} index page(s) -> {len(classified)} kept.")

    print(f"[3/4] Downloading & decoding {len(classified)} chapters (max {MAX_WORKERS} workers, polite throttling)...")
    results: dict[str, tuple[ClassifiedChapter, str, list[str]]] = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:
        futures = {executor.submit(fetch_full_chapter, entry): entry for entry in classified}
        done_count = 0
        for fut in concurrent.futures.as_completed(futures):
            entry, clean_title, paras = fut.result()
            results[entry.filename] = (entry, clean_title, paras)
            done_count += 1
            if done_count % 50 == 0 or done_count == len(classified):
                print(f"      Progress: {done_count} / {len(classified)}")

    print(f"[4/4] Writing raw Markdown chapters & INDEX.md...")
    index_lines = [
        f"# {title_zh} — Raw Chapter Index",
        "",
        f"- **Author:** {author_zh}",
        f"- **Source:** {BOOK_URL}",
        f"- **Chapters Scraped:** {len(classified)}",
        "",
        "| File | Title | Characters |",
        "| :--- | :--- | ---: |",
        f"| [000_Synopsis.md](000_Synopsis.md) | 簡介 — {title_zh} | {sum(len(p) for p in synopsis_paras)} |",
    ]
    for entry in classified:
        _, clean_title, paras = results[entry.filename]
        write_raw_markdown(RAW_CHAPTERS_DIR / entry.filename, clean_title, paras)
        chars = sum(len(p) for p in paras)
        index_lines.append(f"| [{entry.filename}]({entry.filename}) | {clean_title} | {chars} |")

    (RAW_CHAPTERS_DIR / "INDEX.md").write_text("\n".join(index_lines) + "\n", encoding="utf-8")
    print(f"Done! Wrote {len(classified) + 1} files to {RAW_CHAPTERS_DIR}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
