from __future__ import annotations

import json
import sys
import tempfile
import unittest
import http.client
from pathlib import Path
import socketserver
import threading

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import build_reader


class MultiNovelBuilderTests(unittest.TestCase):
    def test_discover_novels_ignores_non_novel_dirs_and_supports_drop_in_folder(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for ignored in [".git", ".github", ".agents", ".superpowers", "site", "docs", "tests", "__pycache__", "empty_dir"]:
                (root / ignored).mkdir()

            # Configured novel with novel.json
            n1 = root / "Novel Alpha"
            (n1 / "translated_chapters").mkdir(parents=True)
            (n1 / "novel.json").write_text(
                json.dumps(
                    {
                        "slug": "novel-alpha",
                        "title": "Novel Alpha",
                        "title_zh": "《甲》",
                        "author": "Author A",
                        "status": "Ongoing",
                        "tags": ["Xianxia"],
                        "synopsis": "Alpha synopsis.",
                    }
                ),
                encoding="utf-8",
            )

            # Drop-in novel without novel.json or GLOSSARY.md
            n2 = root / "My Second Novel"
            (n2 / "translated_chapters").mkdir(parents=True)
            (n2 / "translated_chapters" / "000_Synopsis.md").write_text(
                '[Table of Contents](INDEX.md) | [Next Chapter →](001_Chapter_001.md)\n\n'
                '# Synopsis\n\n'
                'A [salted-fish cultivator](# "Literal CN: 咸鱼") opens a quiet noodle shop in the capital.\n',
                encoding="utf-8",
            )

            novels = build_reader.discover_novels(root)
            slugs = [n.slug for n in novels]
            self.assertEqual(slugs, ["my-second-novel", "novel-alpha"])

            drop_in = next(n for n in novels if n.slug == "my-second-novel")
            self.assertEqual(drop_in.title, "My Second Novel")
            self.assertIn("salted-fish cultivator opens a quiet noodle shop", drop_in.synopsis)
            self.assertNotIn("Literal CN:", drop_in.synopsis)

    def test_resolve_novel_by_slug_rejects_unknown_and_traversal(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "Book One" / "translated_chapters").mkdir(parents=True)

            resolved = build_reader.resolve_novel_by_slug(root, "book-one")
            self.assertIsNotNone(resolved)
            assert resolved is not None
            self.assertEqual(resolved.title, "Book One")

            self.assertIsNone(build_reader.resolve_novel_by_slug(root, "../book-one"))
            self.assertIsNone(build_reader.resolve_novel_by_slug(root, "book-one/../../etc"))
            self.assertIsNone(build_reader.resolve_novel_by_slug(root, "nonexistent"))
            self.assertIsNone(build_reader.resolve_novel_by_slug(root, ""))

    def test_per_novel_progress_db_isolation(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            p1 = root / "Novel A" / "reading_progress.json"
            p2 = root / "Novel B" / "reading_progress.json"
            p1.parent.mkdir(parents=True)
            p2.parent.mkdir(parents=True)

            build_reader.save_progress_db(p1, {"last_read_code": "042", "read_chapters": ["000", "042"]})
            build_reader.save_progress_db(p2, {"last_read_code": "003", "read_chapters": ["001", "002", "003"]})

            db1 = build_reader.load_progress_db(p1)
            db2 = build_reader.load_progress_db(p2)
            self.assertEqual(db1["last_read_code"], "042")
            self.assertEqual(db2["last_read_code"], "003")
            self.assertEqual(db1["read_chapters"], ["000", "042"])
            self.assertEqual(db2["read_chapters"], ["001", "002", "003"])

    def test_build_all_sites_generates_library_and_isolated_novel_readers(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            b1 = root / "The Path to Ascension Begins with the Exam"
            (b1 / "translated_chapters").mkdir(parents=True)
            (b1 / "novel.json").write_text(
                json.dumps(
                    {
                        "slug": "the-path-to-ascension-begins-with-the-exam",
                        "title": "The Path to Ascension Begins with the Exam",
                        "title_zh": "《飞升从考试开始》",
                        "author": "雾入 (Wu Ru)",
                    }
                ),
                encoding="utf-8",
            )
            (b1 / "translated_chapters" / "001_Chapter_001.md").write_text(
                '# Chapter 1: First Exam\n\n—"Begin,"-Zhou Hui said.\n',
                encoding="utf-8",
            )

            b2 = root / "Second Book"
            (b2 / "translated_chapters").mkdir(parents=True)
            (b2 / "translated_chapters" / "001_Chapter_001.md").write_text(
                "# Chapter 1: Dawn\n\nHello world.\n",
                encoding="utf-8",
            )

            summaries = build_reader.build_all_sites(root)
            self.assertEqual(len(summaries), 2)

            site = root / "site"
            self.assertTrue((site / "index.html").exists())
            self.assertTrue((site / "novels_data.js").exists())
            self.assertTrue((site / "favicon.ico").exists())

            lib_html = (site / "index.html").read_text(encoding="utf-8")
            self.assertIn("Translated Novels", lib_html)

            manifest_js = (site / "novels_data.js").read_text(encoding="utf-8")
            self.assertIn("the-path-to-ascension-begins-with-the-exam", manifest_js)
            self.assertIn("second-book", manifest_js)

            r1_html = (site / "the-path-to-ascension-begins-with-the-exam" / "index.html").read_text(encoding="utf-8")
            r2_html = (site / "second-book" / "index.html").read_text(encoding="utf-8")

            # Relative navigation back to library
            self.assertIn("../index.html", r1_html)
            self.assertIn("../index.html", r2_html)

            # Dynamic titles & per-novel storage keys
            self.assertIn("The Path to Ascension Begins with the Exam", r1_html)
            self.assertIn("Second Book", r2_html)
            self.assertNotIn("《飞升从考试开始》", r2_html)

            self.assertIn("reader_progress_db:the-path-to-ascension-begins-with-the-exam", r1_html)
            self.assertIn("ALLOW_LEGACY_STORAGE_MIGRATION = true", r1_html)

            self.assertIn("reader_progress_db:second-book", r2_html)
            self.assertIn("ALLOW_LEGACY_STORAGE_MIGRATION = false", r2_html)
            self.assertIn("IS_LOCAL_SERVER", r2_html)

    def test_http_api_routes_progress_per_novel_and_blocks_invalid_slugs(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "Book One" / "translated_chapters").mkdir(parents=True)
            (root / "Book One" / "translated_chapters" / "001_Chapter_001.md").write_text(
                "# Chapter 1\n\nText.\n", encoding="utf-8"
            )
            build_reader.build_all_sites(root)

            handler_cls = build_reader.make_request_handler(root)
            with socketserver.TCPServer(("127.0.0.1", 0), handler_cls) as httpd:
                port = httpd.server_address[1]
                thread = threading.Thread(target=httpd.serve_forever, daemon=True)
                thread.start()
                try:
                    conn = http.client.HTTPConnection("127.0.0.1", port, timeout=5)
                    conn.request("GET", "/api/novels")
                    r1 = conn.getresponse()
                    self.assertEqual(r1.status, 200)
                    data = json.loads(r1.read().decode("utf-8"))
                    self.assertEqual([n["slug"] for n in data["novels"]], ["book-one"])

                    body = json.dumps({"last_read_code": "001", "read_chapters": ["001"]}).encode("utf-8")
                    conn.request(
                        "POST",
                        "/api/progress?novel=book-one",
                        body=body,
                        headers={"Content-Type": "application/json", "Content-Length": str(len(body))},
                    )
                    r2 = conn.getresponse()
                    self.assertEqual(r2.status, 200)
                    saved = json.loads(r2.read().decode("utf-8"))
                    self.assertEqual(saved["last_read_code"], "001")

                    conn.request("GET", "/api/progress?novel=../book-one")
                    r3 = conn.getresponse()
                    r3.read()
                    self.assertEqual(r3.status, 404)
                    conn.close()
                finally:
                    httpd.shutdown()

    def test_static_build_does_not_leak_personal_reading_progress_into_site_bundles(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            b1 = root / "Secret Progress Book"
            (b1 / "translated_chapters").mkdir(parents=True)
            (b1 / "translated_chapters" / "001_Chapter_001.md").write_text(
                "# Chapter 1\n\nBody.\n", encoding="utf-8"
            )
            build_reader.save_progress_db(
                b1 / "reading_progress.json",
                {"last_read_code": "212", "read_chapters": ["000", "212"], "scroll_positions": {"212": 15500}},
            )

            build_reader.build_all_sites(root)

            novels_js = (root / "site" / "novels_data.js").read_text(encoding="utf-8")
            chapters_js = (root / "site" / "secret-progress-book" / "chapters_data.js").read_text(encoding="utf-8")
            self.assertNotIn('"212"', novels_js)
            self.assertNotIn("15500", chapters_js)

            # Local disk DB remains intact for /api/progress
            disk_db = build_reader.load_progress_db(b1 / "reading_progress.json")
            self.assertEqual(disk_db["last_read_code"], "212")

    def test_reader_preserves_library_theme_and_validates_legacy_migration_json(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            b1 = root / "The Path to Ascension Begins with the Exam"
            (b1 / "translated_chapters").mkdir(parents=True)
            (b1 / "translated_chapters" / "001_Chapter_001.md").write_text(
                "# Chapter 1\n\nBody.\n", encoding="utf-8"
            )
            build_reader.build_all_sites(root)

            r_html = (root / "site" / "the-path-to-ascension-begins-with-the-exam" / "index.html").read_text(
                encoding="utf-8"
            )
            # Library theme takes precedence over default s.theme, and setTheme only writes localStorage when persist is true
            self.assertIn('localStorage.getItem("reader_theme") || s.theme || "midnight"', r_html)
            self.assertNotIn(
                'function setTheme(theme, persist = true) {\n      document.body.setAttribute("data-reader-theme", theme);\n      localStorage.setItem("reader_theme", theme);',
                r_html,
            )
            # Legacy migration validates parsed plain object before writing STORAGE_KEY
            self.assertIn("!Array.isArray(parsed)", r_html)

    def test_translator_skill_scopes_character_voices_per_novel(self) -> None:
        skill_text = (ROOT / ".agents" / "skills" / "novel-translator" / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("active novel's `GLOSSARY.md`", skill_text)
        self.assertIn("Example (*The Path to Ascension Begins with the Exam*)", skill_text)


if __name__ == "__main__":
    unittest.main()
