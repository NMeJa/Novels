# Multi-Novel Repository & Library Hub — Short Design

**Date:** 2026-12-21  
**Size:** Small change (repository root promotion + multi-novel site builder)

## 1. Intent & Why
Promote `Novels/` (`c:\Users\Nick\Desktop\Novels`) into a multi-novel translation hub and GitHub Pages site (`NMeJa/Novels`, titled **Translated Novels**) so new novels can be added as peer folders alongside *The Path to Ascension Begins with the Exam* without needing separate repositories or duplicating reader code.

## 2. Goals, Non-Goals & Anti-Goals
- **Goals:**
  - Make `Novels/` the single Git repository root (preserving full commit history) and rename the existing GitHub repository to `Novels`.
  - Keep *The Path to Ascension Begins with the Exam* isolated in its own subfolder (`Novels/The Path to Ascension Begins with the Exam/`).
  - Build a multi-novel library index at `site/index.html` and per-novel readers at `site/<novel-slug>/index.html` from one shared `build_reader.py`.
  - Isolate reading progress per novel (`reading_progress.json` inside each novel folder locally, and `reader_progress_db:<slug>` in `localStorage` on GitHub Pages).
- **Non-Goals:**
  - Scraping or adding chapters of the new novel in this change (until its source/folder is added).
  - Changing the custom Markdown dialogue/monologue/tooltip syntax or reader theme system.
- **Anti-Goals:**
  - Loading every novel's ~25 MB `chapters_data.js` on the library homepage.
  - Duplicating `build_reader.py` inside every novel folder.
  - Breaking existing reading progress (`reading_progress.json` or browser `localStorage`) for *The Path to Ascension Begins with the Exam*.

## 3. Constraints
- Zero external Python dependencies (`build_reader.py` uses Python 3 standard library only).
- GitHub Pages deploys statically from `./site` via `.github/workflows/pages.yml` using relative URLs so both `https://nmeja.github.io/Novels/` and `http://127.0.0.1:8080/` work identically.
- Preserve the unattended translation workspace rules in `.agents/` (updating paths from single-novel root to `Novels/<Novel Name>/`).

## 4. Approaches Considered
1. **Shared Root Builder + Per-Novel Sub-Sites *(Chosen)*** — Shared `build_reader.py` and `Start_Reader.bat` at `Novels/` auto-discover novel subfolders, build a lightweight library homepage at `site/index.html`, and output each novel's reader to `site/<slug>/`. Avoids code duplication and keeps page loads fast.
2. **Independent Builder Per Novel + Root Wrapper** — Minimal immediate edit to `build_reader.py`, but duplicates ~2,500 lines of builder/UI code in every novel folder.
3. **Single-Page App Switching Novels In-Memory** — Smooth transitions, but loads/swaps 25+ MB JS bundles in a single tab.

## 5. Decided Architecture
- **Repository & GitHub:**
  - Move `.git/`, `.github/`, `.gitignore`, `.agents/`, `build_reader.py`, `Start_Reader.bat`, `reader_icon.ico`, and root `index.html` redirect up to `Novels/`.
  - Rename GitHub repo `NMeJa/The-Path-to-Ascension-Begins-with-the-Exam` → `NMeJa/Novels` and update `origin`.
- **Per-Novel Folder Structure (`Novels/<Novel Title>/`):**
  - Contains `raw_chapters/`, `translated_chapters/`, `GLOSSARY.md`, `reading_progress.json`, `TRANSLATOR_PROMPT.md`, `scraper.py`, and an optional `novel.json` (`slug`, `title`, `title_zh`, `author`, `status`, `tags`, `synopsis`). If `novel.json` is omitted in a future novel folder, sensible defaults are inferred from the folder name and `000_Synopsis.md`.
- **Website & Local Server (`site/`):**
  - `site/index.html`: **Translated Novels** library hub with theme switcher, search/filter if multiple books exist, and cards for each novel showing title, Chinese title, author, synopsis blurb, translated chapter count, and personal read/resume status.
  - `site/<slug>/index.html` + `site/<slug>/chapters_data.js`: Full chapter reader dynamically populated with that novel's titles, featuring a `← Library` button in the sticky header.
  - Local `--serve` API supports `/api/progress?novel=<slug>` and `/api/rebuild` (rebuilding one or all novels and refreshing the library manifest).

## 6. Left to the Builder
- Exact card typography/spacing on the **Translated Novels** library homepage (matching the existing Midnight Ink / Sepia / Immortal Jade / Alabaster Light palette).
- Backward-compatible `localStorage` fallback so existing browser progress under `reader_progress_db` migrates seamlessly to `reader_progress_db:the-path-to-ascension-begins-with-the-exam`.
- Updating root `README.md` and `.agents/` paths for multi-novel usage.
