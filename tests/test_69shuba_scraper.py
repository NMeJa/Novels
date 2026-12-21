from __future__ import annotations

import base64
import importlib.util
import json
import sys
import unittest
from pathlib import Path

NOVEL_DIR = Path(__file__).resolve().parent.parent / "Wizard - The Old Ways Have Fallen, the New Ways Rise"
_SPEC = importlib.util.spec_from_file_location("scraper_69shuba", NOVEL_DIR / "scraper.py")
assert _SPEC is not None and _SPEC.loader is not None
scraper_69shuba = importlib.util.module_from_spec(_SPEC)
sys.modules["scraper_69shuba"] = scraper_69shuba
_SPEC.loader.exec_module(scraper_69shuba)


def _encode_index_payload(
    chapter_ids: list[int],
    prefix: str = "/read/409688/",
    suffix: str = "",
    alphabet: str = "0wKr6A8Ti4vBImbPWuszpNy2tdJLOURnSMjVqD73cYexoFGXQC9hf+51E/ZlagHk",
    key: list[int] | None = None,
) -> str:
    if key is None:
        key = [93, 171, 93, 33, 2, 59, 42, 24, 98, 68, 113, 195, 243]

    def to_base36(n: int) -> str:
        digits = "0123456789abcdefghijklmnopqrstuvwxyz"
        if n == 0:
            return "0"
        out = []
        while n > 0:
            n, r = divmod(n, 36)
            out.append(digits[r])
        return "".join(reversed(out))

    deltas = [to_base36(chapter_ids[0])]
    for prev, curr in zip(chapter_ids, chapter_ids[1:]):
        deltas.append(to_base36(curr - prev))
    plaintext = "\n".join(
        ["1", prefix, suffix, ",".join(deltas), "/indexlist/409688/", "/indexlist/409688/", "/"]
    ).encode("utf-8")

    # Forward transform is reverse -> xor -> custom b64
    enc_bytes = bytearray(len(plaintext))
    for i, ch in enumerate(plaintext):
        enc_bytes[len(plaintext) - 1 - i] = ch ^ key[i % len(key)] ^ ((i * 7 + 13) & 255)

    out_chars: list[str] = []
    for i in range(0, len(enc_bytes), 3):
        chunk = enc_bytes[i : i + 3]
        b0 = chunk[0]
        b1 = chunk[1] if len(chunk) > 1 else 0
        b2 = chunk[2] if len(chunk) > 2 else 0
        n = (b0 << 16) | (b1 << 8) | b2
        out_chars.append(alphabet[(n >> 18) & 63])
        out_chars.append(alphabet[(n >> 12) & 63])
        out_chars.append(alphabet[(n >> 6) & 63] if len(chunk) > 1 else "=")
        out_chars.append(alphabet[n & 63] if len(chunk) > 2 else "=")
    return "".join(out_chars)


def _encode_chapter_payload(
    chunks: list[str],
    order: list[int],
    prev_url: str = "",
    next_url: str = "/read/409688/3145565",
    key: list[int] | None = None,
    seed: int = 216,
    step: int = 10,
) -> str:
    if key is None:
        key = [120, 15, 132, 245, 213, 242, 233, 203, 94, 110, 94, 128, 109]
    plaintext = json.dumps({"c": chunks, "o": order, "p": prev_url, "n": next_url}, ensure_ascii=False).encode("utf-8")
    out = bytearray(len(plaintext))
    prev = seed
    for i, pt in enumerate(plaintext):
        ct = pt ^ key[i % len(key)] ^ ((i * step + prev) & 255)
        out[i] = ct
        prev = ct
    return base64.b64encode(bytes(out)).decode("ascii")


class Shuba69ScraperTests(unittest.TestCase):
    def test_parse_synopsis_extracts_clean_metadata_and_text(self) -> None:
        sample = """
        <html><head>
        <meta property="og:title" content="巫師：舊法已滅，新法崛起"/>
        <meta property="og:novel:author" content="姑蘇獻芹人"/>
        </head><body>
        <div class="intro"><p> 巫師世界大劫之後，文明凋零！<br>三千年後，文明再度興起。</p></div>
        </body></html>
        """
        title, author, paragraphs = scraper_69shuba.parse_synopsis(sample)
        self.assertEqual(title, "巫師：舊法已滅，新法崛起")
        self.assertEqual(author, "姑蘇獻芹人")
        self.assertEqual(paragraphs, ["巫師世界大劫之後，文明凋零！", "三千年後，文明再度興起。"])

    def test_parse_index_page_decodes_inline_script_ids(self) -> None:
        alphabet = "0wKr6A8Ti4vBImbPWuszpNy2tdJLOURnSMjVqD73cYexoFGXQC9hf+51E/ZlagHk"
        encoded = _encode_index_payload([3145527, 3145565, 3145602], alphabet=alphabet)
        part1, part2 = encoded[:20], encoded[20:]
        sample = f"""
        <ul class="last9" id="_t8tz" data-s4lu="{part1}">
          <li class="title"><a href="/book/409688/">返回簡介</a></li>
          <li><span class="_abc ch-item">第1章 穿越、汙染</span></li>
          <li><span class="_abc ch-item">第2章 超前的法治領地</span></li>
          <li><span class="_abc ch-item">第3章 嚇退、莉雅</span></li>
        </ul>
        <script>(function(){{
          var _nlt2=(_x.getAttribute("data-s4lu")||'')+["{part2[:15]}","{part2[15:]}"].join('');
          var _os9l="{alphabet[:23]}"+"{alphabet[23:]}",_k=[(224-131),(152+19),(64^29),(196-163),(74-72),(0^59),(266-224),(119-95),(7+91),(100^32),(200^185),(200^11),(24+219)];
        }})();</script>
        """
        entries = scraper_69shuba.parse_index_page(sample, "https://69shuba.tw")
        self.assertEqual(
            entries,
            [
                ("3145527", "https://69shuba.tw/read/409688/3145527", "第1章 穿越、汙染"),
                ("3145565", "https://69shuba.tw/read/409688/3145565", "第2章 超前的法治領地"),
                ("3145602", "https://69shuba.tw/read/409688/3145602", "第3章 嚇退、莉雅"),
            ],
        )

    def test_classify_entries_filters_leave_slips_and_keeps_numbered_and_final_note(self) -> None:
        raw_entries = [
            ("1", "https://69shuba.tw/read/409688/1", "第1章 穿越、汙染"),
            ("2", "https://69shuba.tw/read/409688/2", "請假條"),
            ("3", "https://69shuba.tw/read/409688/3", "第95章 臨時有事請假一天"),
            ("4", "https://69shuba.tw/read/409688/4", "第343章 檢測、換人"),
            ("5", "https://69shuba.tw/read/409688/5", "對後續更新的說明，祝大家新年快樂！"),
        ]
        classified = scraper_69shuba.classify_entries(raw_entries)
        filenames = [c[2] for c in classified]
        self.assertEqual(
            filenames,
            [
                "001_Chapter_001.md",
                "095_Chapter_095.md",
                "343_Chapter_343.md",
                "999_Author_Note.md",
            ],
        )

    def test_parse_index_page_decodes_lcg_variant_b(self) -> None:
        state_init = 37327
        mul = 214013
        inc = 6061
        sub = 207
        plaintext = "\n".join(
            ["1", "/read/409688/", "", "100,5,10", "/indexlist/409688/", "/indexlist/409688/", "/"]
        ).encode("utf-8")
        state = state_init
        enc = bytearray(len(plaintext))
        for i, ch in enumerate(plaintext):
            state = (state * mul + inc) & 0xFFFFFFFF
            enc[i] = ((ch + sub) & 255) ^ ((state >> 16) & 255)
        b64 = base64.b64encode(bytes(enc)).decode("ascii")
        sample = f"""
        <ul class="last9" id="_x" data-qaued="{b64[:12]}">
          <li><span class="_c ch-item">第1章 甲</span></li>
          <li><span class="_c ch-item">第2章 乙</span></li>
          <li><span class="_c ch-item">第3章 丙</span></li>
        </ul>
        <script>
        var _n=(_x.getAttribute("data-qaued")||'')+["{b64[12:]}"].join('');
        var _d=function(_p){{var _u=atob(_p),_s={state_init}>>>0,_v='',_i,_a;for(_i=0;_i<_u.length;_i++){{_s=((Math.imul?Math.imul(_s,{mul}):0)+{inc})>>>0;_a=((_u.charCodeAt(_i)^((_s>>>16)&255))-{sub}+256)&255;_v+=String.fromCharCode(_a);}}return _v;}};
        </script>
        """
        entries = scraper_69shuba.parse_index_page(sample, "https://69shuba.tw")
        self.assertEqual([e[0] for e in entries], ["1296", "1301", "1337"])

    def test_parse_chapter_html_decodes_body_strips_ads_and_cleans_title(self) -> None:
        chunks = [
            '<p>第二段內容 &amp; <b>粗體</b></p><script>bad()</script>',
            '<div class="reader-ad"><p>廣告文字</p></div>',
            '<p>第一段內容。</p>',
        ]
        encoded = _encode_chapter_payload(chunks, order=[2, 1, 0], prev_url="", next_url="/read/409688/3145565")
        p1, p2 = encoded[:30], encoded[30:]
        sample = f"""
        <h1 class="nr_title" id="nr_title">第1章 穿越、汙染(1 / 1)</h1>
        <div id="nr1">
          <div id="_frzj" data-e0su4="{p1}"><noscript><p>請開啟 JavaScript</p></noscript></div>
        </div>
        <script>(function(){{
          var _k4t4l0=(_mwgid.getAttribute("data-e0su4")||'')+["{p2[:20]}","{p2[20:]}"].join('');
          var _fpj6c=function(_w){{var _x=[(258-138),(191-176),(23^147),(102+143),(24+189),(67^177),(13+220),(90+113),(131-37),(105+5),(179^237),(122+6),(120^21)],_l=atob(_w),_q=216,_r=new Uint8Array(_l.length),_n,_v;for(_n=0;_n<_l.length;_n++){{_v=_l.charCodeAt(_n);_r[_n]=_v^_x[_n%_x.length]^((_n*10+_q)&255);_q=_v;}}return _r;}};
        }})();</script>
        """
        title, paragraphs, prev_u, next_u, page_info = scraper_69shuba.parse_chapter_html(sample)
        self.assertEqual(title, "第1章 穿越、汙染")
        self.assertEqual(paragraphs, ["第一段內容。", "第二段內容 & 粗體"])
        self.assertEqual(prev_u, "")
        self.assertEqual(next_u, "/read/409688/3145565")
        self.assertEqual(page_info, (1, 1))


if __name__ == "__main__":
    unittest.main()
