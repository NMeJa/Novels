# 📚 Translated Novels — Multi-Novel Translation & Reader Hub

A multi-novel web novel translation repository, glossary manager, and static/local HTML reader library.

---

## 📁 Repository Structure

```text
Novels/
├── build_reader.py                              # Shared multi-novel site builder & local progress server
├── Start_Reader.bat                             # One-click Windows launcher for the local library & reader
├── site/                                        # Generated static website (deployed to GitHub Pages)
│   ├── index.html                               # "Translated Novels" multi-novel library homepage
│   ├── novels_data.js                           # Lightweight library manifest
│   └── <novel-slug>/                            # Dedicated reader for each novel
│       ├── index.html
│       └── chapters_data.js
└── The Path to Ascension Begins with the Exam/  # Self-contained folder per novel
    ├── novel.json                               # Optional novel metadata (title, Chinese title, author, tags, synopsis)
    ├── GLOSSARY.md                              # Novel-specific glossary (characters, locations, realms)
    ├── reading_progress.json                    # Local per-novel reading progress (git-ignored)
    ├── raw_chapters/                            # Scraped source chapters (*.md)
    ├── translated_chapters/                     # Translated English chapters (*.md)
    ├── TRANSLATOR_PROMPT.md                     # Novel-specific translation voice & formatting guide
    └── scraper.py                               # Novel-specific source scraper
```

---

## 🚀 Quick Start

### 1. Launch the Local Novels Library & Reader
Double-click **[`Start_Reader.bat`](file:///c:/Users/Nick/Desktop/Novels/Start_Reader.bat)** (or run `py build_reader.py --serve`):
- Automatically discovers all novel folders in `Novels/`, compiles every novel's `GLOSSARY.md` and `translated_chapters/*.md`, builds the **Translated Novels** library homepage at `site/index.html`, and launches the local progress-sync server.
- Each novel saves its reading progress independently (`<Novel Folder>/reading_progress.json` locally, and `reader_progress_db:<slug>` in `localStorage` on GitHub Pages).

### 2. Add a New Novel
Create a new subfolder inside `Novels/` (for example, `Novels/My New Novel/`) containing:
- `translated_chapters/` (and/or `raw_chapters/`)
- `GLOSSARY.md` (optional)
- `novel.json` (optional — inferred automatically from the folder name and `000_Synopsis.md` if omitted):
  ```json
  {
    "slug": "my-new-novel",
    "title": "My New Novel",
    "title_zh": "《新小说》",
    "author": "Author Name",
    "status": "Ongoing",
    "tags": ["Xianxia", "Adventure"],
    "synopsis": "Short description shown on the library homepage card."
  }
  ```
Then run `py build_reader.py` (or click **🔄 Sync Files** in the local reader) to add it to the website!
