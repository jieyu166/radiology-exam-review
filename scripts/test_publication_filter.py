#!/usr/bin/env python3
"""Tests for the publication filter (change content-review-signals).

HTML comments (including Obsidian SR scheduling comments) and summary-graphic callouts
awaiting physician review must never reach the published raw notes, while every line
keeps its source line number.
"""
from __future__ import annotations

import hashlib
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from vault_site.compiler import build_package, filter_publication_text, validate_package  # noqa: E402


PENDING = "> [!info] Summary 圖・待醫師覆核"
REVIEWED = "> [!info] Summary 圖・醫師已覆核"


def _sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


class FilterPublicationTextTests(unittest.TestCase):
    def assertSameLineCount(self, source: str, published: str) -> None:
        self.assertEqual(len(source.splitlines()), len(published.splitlines()))

    def test_sr_comment_line_is_emptied(self) -> None:
        source = "Q\n??\n**Ans: B**\nExplanation\n<!--SR:!2026-07-21,20,250-->\n"
        result = filter_publication_text(source)
        self.assertTrue(result.changed)
        self.assertNotIn("<!--", result.text)
        self.assertEqual(result.text.splitlines()[4], "")
        self.assertEqual(result.html_comments, 1)
        self.assertSameLineCount(source, result.text)

    def test_inline_and_multiline_comments(self) -> None:
        source = "keep <!-- hidden --> tail\n<!--\nsecret line\n-->\nafter --> stays\n"
        result = filter_publication_text(source)
        lines = result.text.splitlines()
        self.assertEqual(lines[0], "keep  tail")
        self.assertEqual(lines[1:4], ["", "", ""])
        self.assertEqual(lines[4], "after --> stays")
        self.assertEqual(result.html_comments, 2)
        self.assertNotIn("secret", result.text)
        self.assertSameLineCount(source, result.text)

    def test_comment_closing_mid_line_keeps_trailing_text(self) -> None:
        result = filter_publication_text("<!-- start\nend --> visible\n")
        self.assertEqual(result.text.splitlines(), ["", " visible"])

    def test_fenced_code_is_not_filtered(self) -> None:
        source = "```html\n<!-- keep -->\n> [!info] Summary 圖・待醫師覆核\n```\n<!-- drop -->\n"
        result = filter_publication_text(source)
        lines = result.text.splitlines()
        self.assertEqual(lines[1], "<!-- keep -->")
        self.assertEqual(lines[2], "> [!info] Summary 圖・待醫師覆核")
        self.assertEqual(lines[4], "")
        self.assertEqual(result.pending_summary_callouts, [])

    def test_frontmatter_is_not_filtered(self) -> None:
        source = "---\nnote: <!-- not a body comment -->\n---\n<!-- body -->\ntext\n"
        result = filter_publication_text(source, body_start_line=4)
        lines = result.text.splitlines()
        self.assertEqual(lines[1], "note: <!-- not a body comment -->")
        self.assertEqual(lines[3], "")
        self.assertEqual(result.html_comments, 1)

    def test_pending_summary_callout_block_is_emptied(self) -> None:
        source = (
            "# title\n\n"
            f"{PENDING}\n"
            "> ![Summary 圖：示意](https://img.example/i/a.png)\n"
            "> ![[summary-graphics/x.png]]\n"
            "> 教學示意，待醫師覆核。\n"
            "\n"
            "**Lead paragraph stays.**\n"
        )
        result = filter_publication_text(source)
        lines = result.text.splitlines()
        self.assertEqual(lines[2:6], ["", "", "", ""])
        self.assertEqual(lines[7], "**Lead paragraph stays.**")
        self.assertEqual(result.pending_summary_callouts, [{
            "startLine": 3, "endLine": 6,
            "embeds": ["summary-graphics/x.png", "https://img.example/i/a.png"],
        }])
        self.assertSameLineCount(source, result.text)

    def test_pending_callout_with_fold_marker_and_other_type(self) -> None:
        result = filter_publication_text("> [!note]- Summary 圖・待醫師覆核（v2）\n> body\n")
        self.assertEqual(result.text, "\n\n")
        self.assertEqual(len(result.pending_summary_callouts), 1)

    def test_reviewed_summary_callout_is_kept(self) -> None:
        source = f"{REVIEWED}\n> ![img](https://img.example/i/b.png)\n"
        result = filter_publication_text(source)
        self.assertFalse(result.changed)
        self.assertEqual(result.text, source)
        self.assertEqual(result.pending_summary_callouts, [])

    def test_unterminated_comment_hides_rest_and_reports_line(self) -> None:
        source = "visible\n<!-- never closed\nhidden\n"
        result = filter_publication_text(source)
        self.assertEqual(result.text.splitlines(), ["visible", "", ""])
        self.assertEqual(result.unterminated_comment_line, 2)

    def test_crlf_line_endings_are_preserved(self) -> None:
        source = "a\r\n<!-- x -->\r\nb\r\n"
        result = filter_publication_text(source)
        self.assertEqual(result.text, "a\r\n\r\nb\r\n")

    def test_unchanged_text_is_returned_verbatim(self) -> None:
        source = "plain\n> [!note] Callout\n> body\n"
        result = filter_publication_text(source)
        self.assertFalse(result.changed)
        self.assertEqual(result.text, source)


class PublicationFilterBuildTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.vault = self.root / "vault"
        (self.vault / "concepts").mkdir(parents=True)
        (self.vault / "questions" / "2016").mkdir(parents=True)
        self.concept_source = (
            "---\nname: Breast BPE\nsubspecialty: [Breast]\n---\n"
            "# breast-bpe\n\n"
            f"{PENDING}\n"
            "> ![[summary-graphics/breast-bpe.png]]\n"
            "> 教學示意，待醫師覆核。\n"
            "\n"
            f"{REVIEWED}\n"
            "> ![Reviewed](https://img.example/i/ok.png)\n"
            "\n"
            "## Summary\n- point\n"
        )
        (self.vault / "concepts" / "breast-bpe.md").write_text(self.concept_source, encoding="utf-8")
        self.question_source = (
            "---\nid: 2016-001\nyear: [2016]\nsubspecialty: GU\nchecked: false\n---\n"
            "#交換 Which is correct?\n"
            "(A) One\n(B) Two\n(C) Three\n(D) Four\n(E) Five\n??\n"
            "**Ans: B**\nExplanation.\n"
            "<!--SR:!2026-07-21,20,250-->\n"
        )
        (self.vault / "questions" / "2016" / "2016-001.md").write_text(self.question_source, encoding="utf-8")
        (self.vault / "concepts" / "plain.md").write_text("---\nname: Plain\n---\n# Plain\n", encoding="utf-8")

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def _build(self):
        output = self.root / "dist"
        result = build_package(self.vault, output, strict=True)
        return result, output

    def test_pending_callout_with_missing_local_image_builds(self) -> None:
        result, output = self._build()
        self.assertTrue(result.ok, result.errors)
        self.assertNotIn("missing_required_asset", {error["code"] for error in result.errors})
        raw = (output / "notes/concepts/breast-bpe.md").read_text(encoding="utf-8")
        self.assertNotIn("待醫師覆核", raw)
        self.assertNotIn("summary-graphics/breast-bpe.png", raw)
        self.assertIn("Summary 圖・醫師已覆核", raw)
        self.assertIn("https://img.example/i/ok.png", raw)
        self.assertEqual(len(raw.splitlines()), len(self.concept_source.splitlines()))
        record = json.loads((output / "records/concept/breast-bpe.json").read_text(encoding="utf-8"))
        self.assertEqual(record["embeds"], [])
        self.assertFalse((output / "assets").exists() and any((output / "assets").iterdir()))

    def test_pending_callout_with_present_local_image_is_not_published(self) -> None:
        (self.vault / "summary-graphics").mkdir()
        (self.vault / "summary-graphics" / "breast-bpe.png").write_bytes(b"pending-image")
        result, output = self._build()
        self.assertTrue(result.ok, result.errors)
        assets = list((output / "assets").glob("*")) if (output / "assets").exists() else []
        self.assertEqual(assets, [])

    def test_filtered_raw_note_hashes(self) -> None:
        result, output = self._build()
        self.assertTrue(result.ok, result.errors)
        manifest = {entry["id"]: entry for entry in json.loads((output / "manifest.json").read_text(encoding="utf-8"))["entries"]}
        question_raw = (output / "notes/questions/2016/2016-001.md").read_bytes()
        self.assertNotIn(b"<!--", question_raw)
        source_bytes = (self.vault / "questions/2016/2016-001.md").read_bytes()
        entry = manifest["2016-001"]
        self.assertEqual(entry["sourceSha256"], _sha(source_bytes))
        self.assertEqual(entry["publishedSha256"], _sha(question_raw))
        self.assertNotEqual(entry["sourceSha256"], entry["publishedSha256"])
        record = json.loads((output / "records/question/2016-001.json").read_text(encoding="utf-8"))
        self.assertEqual(record["sourceSha256"], entry["sourceSha256"])
        self.assertEqual(record["publishedSha256"], entry["publishedSha256"])
        self.assertEqual(record["sr"]["back"], {"startLine": 14, "endLine": 16})
        self.assertIs(record["frontmatter"]["checked"], False)
        plain_raw = (output / "notes/concepts/plain.md").read_bytes()
        self.assertEqual(plain_raw, (self.vault / "concepts/plain.md").read_bytes())
        self.assertEqual(manifest["plain"]["publishedSha256"], manifest["plain"]["sourceSha256"])
        questions = json.loads((output / "indexes/questions.json").read_text(encoding="utf-8"))["entries"]
        self.assertIs(questions[0]["checked"], False)

    def test_build_report_counts_exclusions(self) -> None:
        result, output = self._build()
        report = json.loads((output / "build-report.json").read_text(encoding="utf-8"))
        self.assertEqual(report["counts"]["excludedPendingSummaryImages"], 1)
        self.assertEqual(report["counts"]["strippedHtmlComments"], 1)
        self.assertEqual(report["excludedPendingSummaryImages"], [{
            "sourcePath": "concepts/breast-bpe.md", "startLine": 7, "endLine": 9,
            "embeds": ["summary-graphics/breast-bpe.png"],
        }])
        self.assertNotIn("unknown_safe_markdown", {item["code"] for item in report["warnings"] if item["sourcePath"].startswith("questions/")})

    def test_unterminated_comment_is_a_warning(self) -> None:
        (self.vault / "concepts" / "open.md").write_text("---\nname: Open\n---\n# Open\nvisible\n<!-- oops\nhidden\n", encoding="utf-8")
        result, output = self._build()
        self.assertTrue(result.ok, result.errors)
        codes = [(item["code"], item.get("line")) for item in result.warnings if item["sourcePath"] == "concepts/open.md"]
        self.assertIn(("unterminated_html_comment", 6), codes)
        self.assertNotIn("hidden", (output / "notes/concepts/open.md").read_text(encoding="utf-8"))

    def test_validator_accepts_filtered_and_rejects_unfiltered_raw(self) -> None:
        result, output = self._build()
        self.assertTrue(result.ok, result.errors)
        validated = validate_package(self.vault, output)
        self.assertTrue(validated.ok, validated.errors)
        (output / "notes/questions/2016/2016-001.md").write_bytes((self.vault / "questions/2016/2016-001.md").read_bytes())
        tampered = validate_package(self.vault, output)
        self.assertIn(("raw_source_hash_mismatch", "questions/2016/2016-001.md"), {(error["code"], error["sourcePath"]) for error in tampered.errors})

    def test_repeated_filtered_build_is_deterministic(self) -> None:
        first = self.root / "first"
        second = self.root / "second"
        build_package(self.vault, first, strict=True)
        build_package(self.vault, second, strict=True)
        tree = lambda root: {p.relative_to(root).as_posix(): _sha(p.read_bytes()) for p in sorted(root.rglob("*")) if p.is_file()}
        self.assertEqual(tree(first), tree(second))

    def test_vault_sources_are_never_modified(self) -> None:
        before = {p: p.read_bytes() for p in self.vault.rglob("*.md")}
        self._build()
        self.assertEqual(before, {p: p.read_bytes() for p in self.vault.rglob("*.md")})


if __name__ == "__main__":
    unittest.main()
