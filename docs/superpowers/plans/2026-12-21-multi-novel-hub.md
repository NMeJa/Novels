# Multi-Novel Repository & Library Hub Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Promote `Novels/` into a multi-novel Git repository (`NMeJa/Novels`) with *The Path to Ascension Begins with the Exam* in its own subfolder, a shared **Translated Novels** library homepage at `site/index.html`, and per-novel readers at `site/<slug>/`.

**Architecture:** Move `.git/`, `.github/`, `.agents/`, `build_reader.py`, and `Start_Reader.bat` up to `Novels/`, keeping each novel's chapters, `GLOSSARY.md`, `reading_progress.json`, scraper, and optional `novel.json` inside `Novels/<Novel Title>/`. Refactor `build_reader.py` to auto-discover novel folders, build a lightweight `site/index.html` + `site/novels_data.js` library hub, compile each novel into `site/<slug>/index.html` + `site/<slug>/chapters_data.js`, and serve per-novel `/api/progress?novel=<slug>` and `/api/rebuild` endpoints locally.

**Tech Stack:** Python 3 standard library (`pathlib`, `json`, `http.server`, `unittest`), HTML5, Tailwind CSS CDN, vanilla JavaScript, GitHub Actions (`actions/deploy-pages@v4`), GitHub CLI (`gh`).

**Spec:** `docs/superpowers/specs/2026-12-21-multi-novel-hub-design.md`

## Global Constraints

- Zero external Python dependencies (`build_reader.py` and tests use Python 3 standard library only).
- GitHub Pages deploys statically from `./site` via `.github/workflows/pages.yml` using relative URLs so both `https://nmeja.github.io/Novels/` and `http://127.0.0.1:8080/` work identically.
- Preserve full Git commit history when promoting `.git/` to `Novels/`.
- Preserve existing reading progress (`reading_progress.json` on disk and legacy `reader_progress_db` in browser `localStorage` for *The Path to Ascension Begins with the Exam*).
- Preserve unattended translation rules in `.agents/` while updating paths for `Novels/<Novel Title>/`.

## Review Focus

1. **Drop-in novel folder without `novel.json` or `GLOSSARY.md`:** A folder containing `translated_chapters/` (or `raw_chapters/`) with no `novel.json` must still be discovered, slugified from its folder name, given inferred title/synopsis defaults, and built without errors.
2. **Legacy `localStorage` migration without cross-novel leakage:** Existing browser progress under `reader_progress_db` must migrate into `reader_progress_db:the-path-to-ascension-begins-with-the-exam` when that key is absent, and must never populate a different novel's progress key.
3. **Invalid or path-traversal `novel` query parameter in local API:** Requests to `/api/progress?novel=../etc` or an unknown slug must be rejected (`resolve_novel_by_slug` returns `None`, HTTP `404`) without touching files outside discovered novel directories.
4. **Non-novel directories at repository root:** Folders such as `.git`, `.github`, `.agents`, `site`, `docs`, `tests`, `__pycache__`, and arbitrary folders lacking `novel.json`, `translated_chapters/`, and `raw_chapters/` must be ignored by `discover_novels`.
5. **Relative URLs under GitHub Pages subpath (`/Novels/`):** `site/index.html` must link to `./<slug>/` (never `/<slug>/`), and `site/<slug>/index.html` must link back to `../index.html` (never `/`) and avoid firing `POST /api/progress` on non-localhost hosts (`*.github.io`).

---

### Task 1: Promote Repository Root to `Novels/` & Configure First Novel Folder

**Files:**
- Move to `c:\Users\Nick\Desktop\Novels\`: `.git/`, `.github/`, `.gitignore`, `.agents/`, `build_reader.py`, `Start_Reader.bat`, `reader_icon.ico`, `index.html`
- Delete legacy per-novel build artifacts inside `The Path to Ascension Begins with the Exam\`: `site/`, `Launch Novel Reader.lnk`, `Open Reader (Icon).url`
- Create: `The Path to Ascension Begins with the Exam/novel.json`
- Create: `README.md` (at `Novels/README.md`, keeping novel-specific `The Path to Ascension Begins with the Exam/README.md`)
- Modify: `.gitignore`, `Start_Reader.bat`, `index.html`, `.agents/rules/translation-hub.md`, `.agents/skills/novel-translator/SKILL.md`

**Interfaces:**
- Produces:
  - Repository root at `c:\Users\Nick\Desktop\Novels` with intact `HEAD` commit history.
  - `The Path to Ascension Begins with the Exam/novel.json` containing keys: `slug` (`"the-path-to-ascension-begins-with-the-exam"`), `title` (`"The Path to Ascension Begins with the Exam"`), `title_zh` (`"《飞升从考试开始》"`), `author` (`"雾入 (Wu Ru)"`), `status` (`"Completed"`), `tags` (`["Xianxia", "Comedy", "Academy", "Sect Building"]`), `synopsis` (short plain-text summary).

- [ ] **Step 1: Move repository root directories and shared files up to `Novels/`**

Move `.git`, `.github`, `.agents`, `.gitignore`, `build_reader.py`, `Start_Reader.bat`, `reader_icon.ico`, and `index.html` from `c:\Users\Nick\Desktop\Novels\The Path to Ascension Begins with the Exam\` to `c:\Users\Nick\Desktop\Novels\`, and delete `The Path to Ascension Begins with the Exam\site`, `Launch Novel Reader.lnk`, and `Open Reader (Icon).url`.

- [ ] **Step 2: Create `The Path to Ascension Begins with the Exam/novel.json`**

Write `novel.json` with `slug: "the-path-to-ascension-begins-with-the-exam"`, `title: "The Path to Ascension Begins with the Exam"`, `title_zh: "《飞升从考试开始》"`, `author: "雾入 (Wu Ru)"`, `status: "Completed"`, `tags: ["Xianxia", "Comedy", "Academy", "Sect Building"]`, and `synopsis` summarizing Zhou Hui's accidental cultivation-world exam revolution.

- [ ] **Step 3: Update `.gitignore`, root `index.html`, `Start_Reader.bat`, root `README.md`, and `.agents/` files**

- In `.gitignore`: ignore `**/reading_progress.json` (and root `reading_progress.json`), `**/.cache/`, `**/__pycache__/`, `*.lnk`, `*.url`.
- In root `index.html`: update `<title>` to `Translated Novels` (redirecting to `site/`).
- In `Start_Reader.bat`: update window title and banner to `Translated Novels — Local Library & Reader` and shortcut name to `Launch Novels Library.lnk`.
- In `Novels/README.md`: document the multi-novel folder layout, how `Start_Reader.bat` / `build_reader.py` builds all novels into `site/`, and how to add a new novel folder (`raw_chapters/`, `translated_chapters/`, `GLOSSARY.md`, optional `novel.json`).
- In `.agents/rules/translation-hub.md` and `.agents/skills/novel-translator/SKILL.md`: update workspace boundary to `c:\Users\Nick\Desktop\Novels` and specify resolving `raw_chapters/`, `translated_chapters/`, `GLOSSARY.md`, and `TRANSLATOR_PROMPT.md` inside the target novel's subfolder (`c:\Users\Nick\Desktop\Novels\<Novel Folder>\`) while keeping the strict zero-`run_command` rule during chapter translation.

- [ ] **Step 4: Verify Git repository health at `Novels/`**

Run: `git -C "c:\Users\Nick\Desktop\Novels" log -n 1 --oneline; git -C "c:\Users\Nick\Desktop\Novels" status --short | Select-Object -First 20`
Expected: `75ce3fa Done` (commit history intact) and git working tree anchored at `Novels/`.

---

### Task 2: Refactor `build_reader.py` for Multi-Novel Library & Per-Novel Readers

**Files:**
- Create: `tests/test_multi_novel_builder.py`
- Modify: `build_reader.py`

**Interfaces:**
- Consumes: `Novels/<Novel Folder>/novel.json` (optional), `raw_chapters/`, `translated_chapters/`, `GLOSSARY.md`, `reading_progress.json`.
- Produces in `build_reader.py`:
  - `@dataclass class NovelConfig`: `folder: Path`, `slug: str`, `title: str`, `title_zh: str`, `author: str`, `status: str`, `tags: list[str]`, `synopsis: str` (plus properties `raw_dir`, `translated_dir`, `glossary_file`, `progress_file`).
  - `discover_novels(root_dir: Path = ROOT_DIR) -> list[NovelConfig]`
  - `resolve_novel_by_slug(root_dir: Path, slug: str) -> NovelConfig | None`
  - `load_progress_db(progress_file: Path) -> dict[str, Any]`
  - `save_progress_db(progress_file: Path, data: dict[str, Any]) -> dict[str, Any]`
  - `build_novel_site(novel: NovelConfig, site_root: Path = SITE_DIR) -> dict[str, Any]`
  - `build_all_sites(root_dir: Path = ROOT_DIR) -> list[dict[str, Any]]` (builds `site/<slug>/index.html`, `site/<slug>/chapters_data.js`, `site/novels_data.js`, `site/index.html`, `site/favicon.ico`, and `reader_icon.ico`).

- [ ] **Step 1: Write failing unit tests in `tests/test_multi_novel_builder.py`**

Cover all core multi-novel behaviors and the 5 Review Focus cases using `tempfile.TemporaryDirectory`:
```python
import json
import tempfile
import unittest
from pathlib import Path
import build_reader


class MultiNovelBuilderTests(unittest.TestCase):
    def test_discover_novels_ignores_non_novel_dirs_and_supports_drop_in_folder(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for ignored in [".git", ".github", ".agents", "site", "docs", "tests", "empty_dir"]:
                (root / ignored).mkdir()
            # Configured novel with novel.json
            n1 = root / "Novel Alpha"
            (n1 / "translated_chapters").mkdir(parents=True)
            (n1 / "novel.json").write_text(
                json.dumps({"slug": "novel-alpha", "title": "Novel Alpha", "title_zh": "《甲》", "author": "Author A"}),
                encoding="utf-8",
            )
            # Drop-in novel without novel.json or GLOSSARY.md
            n2 = root / "My Second Novel"
            (n2 / "translated_chapters").mkdir(parents=True)
            (n2 / "translated_chapters" / "000_Synopsis.md").write_text(
                "# Synopsis\n\nA cultivator opens a noodle shop.\n", encoding="utf-8"
            )

            novels = build_reader.discover_novels(root)
            slugs = [n.slug for n in novels]
            self.assertEqual(slugs, ["my-second-novel", "novel-alpha"])
            drop_in = next(n for n in novels if n.slug == "my-second-novel")
            self.assertEqual(drop_in.title, "My Second Novel")
            self.assertIn("noodle shop", drop_in.synopsis)

    def test_resolve_novel_by_slug_rejects_unknown_and_traversal(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "Book One" / "translated_chapters").mkdir(parents=True)
            self.assertIsNotNone(build_reader.resolve_novel_by_slug(root, "book-one"))
            self.assertIsNone(build_reader.resolve_novel_by_slug(root, "../book-one"))
            self.assertIsNone(build_reader.resolve_novel_by_slug(root, "nonexistent"))

    def test_build_all_sites_generates_library_and_isolated_novel_readers(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            b1 = root / "The Path to Ascension Begins with the Exam"
            (b1 / "translated_chapters").mkdir(parents=True)
            (b1 / "translated_chapters" / "001_Chapter_001.md").write_text(
                "# Chapter 1: First Exam\n\n—\"Begin,\"-Zhou Hui said.\n", encoding="utf-8"
            )
            b2 = root / "Second Book"
            (b2 / "translated_chapters").mkdir(parents=True)
            (b2 / "translated_chapters" / "001_Chapter_001.md").write_text(
                "# Chapter 1: Dawn\n\nHello world.\n", encoding="utf-8"
            )

            summaries = build_reader.build_all_sites(root)
            self.assertEqual(len(summaries), 2)

            site = root / "site"
            self.assertTrue((site / "index.html").exists())
            self.assertTrue((site / "novels_data.js").exists())

            lib_html = (site / "index.html").read_text(encoding="utf-8")
            self.assertIn("Translated Novels", lib_html)

            r1_html = (site / "the-path-to-ascension-begins-with-the-exam" / "index.html").read_text(encoding="utf-8")
            r2_html = (site / "second-book" / "index.html").read_text(encoding="utf-8")

            # Relative navigation & per-novel storage keys
            self.assertIn("../index.html", r1_html)
            self.assertIn("reader_progress_db:the-path-to-ascension-begins-with-the-exam", r1_html)
            self.assertIn("ALLOW_LEGACY_STORAGE_MIGRATION = true", r1_html)

            self.assertIn("reader_progress_db:second-book", r2_html)
            self.assertIn("ALLOW_LEGACY_STORAGE_MIGRATION = false", r2_html)
```

- [ ] **Step 2: Run unit tests to verify they fail**

Run: `python -m unittest discover -s "c:\Users\Nick\Desktop\Novels\tests" -v`
Expected: FAIL with `AttributeError: module 'build_reader' has no attribute 'discover_novels'`

- [ ] **Step 3: Implement multi-novel discovery, per-novel reader generation, library index, and server routes in `build_reader.py`**

Implement the exact signatures in `Interfaces`:
- `discover_novels(root_dir)` scans immediate subdirectories of `root_dir`, skipping hidden folders (`.` prefix) and `{"site", "docs", "tests", "__pycache__", "venv", ".venv", "node_modules"}`, selecting any directory that has `novel.json`, `translated_chapters/`, or `raw_chapters/`. Loads `novel.json` if present; otherwise infers `slug = slugify(folder.name)`, `title = folder.name`, and extracts the first non-heading prose paragraph from `translated_chapters/000_Synopsis.md` (stripped of markdown tooltip syntax) as `synopsis`.
- `load_progress_db(progress_file)` / `save_progress_db(progress_file, data)` operate on each novel's own `reading_progress.json`.
- Update `READER_HTML_TEMPLATE` (rendered via helper `render_reader_html(novel: NovelConfig) -> str`):
  - Inject novel-specific `<title>`, header Chinese/subtitle label, `NOVEL_SLUG`, `STORAGE_KEY = "reader_progress_db:" + NOVEL_SLUG`, and `ALLOW_LEGACY_STORAGE_MIGRATION` (`True` only when `novel.slug == "the-path-to-ascension-begins-with-the-exam"`).
  - Add a `← Library` anchor (`href="../index.html"`) on the left of the sticky header next to the `📑 Chapters` button.
  - Only call `/api/progress?novel=${encodeURIComponent(NOVEL_SLUG)}` and `/api/rebuild?novel=${encodeURIComponent(NOVEL_SLUG)}` when `window.location.hostname === "127.0.0.1" || window.location.hostname === "localhost"`, using `localStorage.getItem(STORAGE_KEY)` (with one-time fallback read from `"reader_progress_db"` if `ALLOW_LEGACY_STORAGE_MIGRATION` is true) everywhere else.
- Add `LIBRARY_HTML_TEMPLATE` + `site/novels_data.js` (`window.NOVELS_LIBRARY_DATA`):
  - Supports the same 4 color themes (`midnight`, `sepia`, `jade`, `light`, synced with `localStorage.getItem("reader_theme")`), search bar when filtering novels, summary stats banner (total novels, total translated chapters, total words), and responsive novel cards showing tags, status pill, `title`, `title_zh`, `author`, `synopsis`, translated/total chapter count, total word count, live personal reading progress (`X Read • Last: #code` read from `localStorage.getItem("reader_progress_db:" + slug)` or local `/api/progress?novel=<slug>`), and a `Read Novel →` / `Continue Reading →` link to `./${slug}/`.
- Update `serve_site(port)` (`ReaderRequestHandler` using `urllib.parse.urlsplit` + `parse_qs`):
  - `GET /api/novels`: returns current library summary JSON.
  - `GET /api/progress?novel=<slug>` & `POST /api/progress?novel=<slug>`: resolves `novel = resolve_novel_by_slug(ROOT_DIR, slug)`; returns `404` if `None`, otherwise loads/saves `novel.progress_file`.
  - `GET/POST /api/rebuild` (optional `?novel=<slug>`): rebuilds all sites via `build_all_sites(ROOT_DIR)` so both the novel reader and `site/novels_data.js` stay in sync.

- [ ] **Step 4: Run unit tests and full site build to verify everything passes**

Run: `python -m unittest discover -s "c:\Users\Nick\Desktop\Novels\tests" -v; python "c:\Users\Nick\Desktop\Novels\build_reader.py"`
Expected: All 3 unit tests PASS, and `build_reader.py` outputs `site/index.html`, `site/novels_data.js`, and `site/the-path-to-ascension-begins-with-the-exam/index.html` + `chapters_data.js` (260/260 translated chapters).

---

### Task 3: Rename GitHub Repository to `Novels`, Commit & Deploy

**Files:**
- Modify Git remote & GitHub repository metadata (`NMeJa/The-Path-to-Ascension-Begins-with-the-Exam` → `NMeJa/Novels`)
- Commit all moved/updated/generated files in `c:\Users\Nick\Desktop\Novels`

**Interfaces:**
- Consumes: Passing multi-novel build output in `site/` from Task 2.
- Produces: Updated `origin` remote `https://github.com/NMeJa/Novels.git` with `main` pushed and GitHub Pages workflow triggered.

- [ ] **Step 1: Rename GitHub repository to `Novels` and update local `origin` URL**

Run (outside sandbox for GitHub auth/network): `gh repo rename Novels -R NMeJa/The-Path-to-Ascension-Begins-with-the-Exam --yes`
Then update remote: `git -C "c:\Users\Nick\Desktop\Novels" remote set-url origin https://github.com/NMeJa/Novels.git`
Expected: Repository renamed to `NMeJa/Novels` (or if `Novels` is already taken on the account, `Translated-Novels` with matching remote URL).

- [ ] **Step 2: Commit the multi-novel restructure and push to `origin/main`**

Stage all changes (`git add -A`), verify `reading_progress.json` and `.cache/` are NOT staged (`git status`), commit (`git commit -m "feat: restructure repo into multi-novel hub and library site"`), and push (`git push origin main`).

- [ ] **Step 3: Verify remote push and GitHub Actions Pages workflow**

Run: `gh run list -R NMeJa/Novels --limit 3`
Expected: `Deploy Reader to GitHub Pages` workflow triggered/succeeded on `main`.
