# 🧙 *Wizard: The Old Ways Have Fallen, the New Ways Rise* (《巫師：舊法已滅，新法崛起》)

- **Author:** 姑蘇獻芹人 (Gusu Xianqinren)
- **Source:** `https://69shuba.tw/book/409688/` (`https://69shuba.tw/indexlist/409688/`)
- **Status:** Ongoing (343 numbered chapters + Synopsis scraped)

---

## 📁 Folder Structure

- [`novel.json`](file:///c:/Users/Nick/Desktop/Novels/Wizard%20-%20The%20Old%20Ways%20Have%20Fallen,%20the%20New%20Ways%20Rise/novel.json) — Library metadata card for the root **Translated Novels** website.
- [`scraper.py`](file:///c:/Users/Nick/Desktop/Novels/Wizard%20-%20The%20Old%20Ways%20Have%20Fallen,%20the%20New%20Ways%20Rise/scraper.py) — Zero-dependency Python 3 scraper for `69shuba.tw/indexlist/409688/` (caches pages in `.cache/pages/` and outputs clean UTF-8 Markdown into `raw_chapters/`).
- [`GLOSSARY.md`](file:///c:/Users/Nick/Desktop/Novels/Wizard%20-%20The%20Old%20Ways%20Have%20Fallen,%20the%20New%20Ways%20Rise/GLOSSARY.md) — Single Source of Truth for Westernized fantasy character names, locations, runes, anomalies, and magic system terms.
- [`TRANSLATOR_PROMPT.md`](file:///c:/Users/Nick/Desktop/Novels/Wizard%20-%20The%20Old%20Ways%20Have%20Fallen,%20the%20New%20Ways%20Rise/TRANSLATOR_PROMPT.md) — Literary persona, custom typography rules, and `69shuba.tw` S2T corruption repair instructions.
- `raw_chapters/` — Scraped Chinese chapters (`000_Synopsis.md`, `001_Chapter_001.md` .. `343_Chapter_343.md`).
- `translated_chapters/` — Translated English chapters compiled automatically by [`build_reader.py`](file:///c:/Users/Nick/Desktop/Novels/build_reader.py).

---

## 🚀 Ready-to-Use Kickoff Prompt for Gemini Neon + Gemini Helium

Open a fresh chat with **`Gemini Neon (High)`** (or **`Orchestrator (Neon)`** — optionally with `/goal` for overnight unattended translation) and paste:

```text
Act as Chief Editor & Quality Reviewer for "Wizard - The Old Ways Have Fallen, the New Ways Rise" (c:\Users\Nick\Desktop\Novels\Wizard - The Old Ways Have Fallen, the New Ways Rise).

Follow .agents/rules/translation-hub.md, .agents/skills/novel-translator/SKILL.md, and this novel's TRANSLATOR_PROMPT.md strictly (ZERO run_command calls during translation/review!).

Translate Chapters 2 through 20 sequentially using the Two-Stage Subagent Loop:
1. Stage 1: Invoke a `self` subagent with Model "Gemini Helium (High)" (or "Gemini Helium (Medium)") to translate raw_chapters/{k:03d}_Chapter_{k:03d}.md unabridged into translated_chapters/{k:03d}_Chapter_{k:03d}.md and update GLOSSARY.md, repairing any 69shuba.tw S2T conversion artifacts (like 計程車 for 的士).
2. Stage 2: Read the ENTIRE translated chapter alongside raw_chapters/{k:03d}_Chapter_{k:03d}.md to audit 100% completeness, S2T repairs, glossary/pronoun consistency, [MONOLOGUE] brackets, —"Speech,"-Speaker tags, unattributed speaker tooltips, and idiom tooltips. Fix any issues directly before advancing to Chapter k+1.
```

Once a batch is complete, run [`Start_Reader.bat`](file:///c:/Users/Nick/Desktop/Novels/Start_Reader.bat) or `py build_reader.py` at `Novels/` to compile all new chapters into `site/`.
