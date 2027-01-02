import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

CHECK = Path(__file__).parent.parent / "skills/docs-init/check.py"
PAGE = '<html><head><title>T</title><meta name="docs-sources" content="{sources}"></head><body>{body}</body></html>'


class DocsCheck(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.write("README.md", "# P\n\n[docs](docs/README.md)")
        self.write("CONTRIBUTING.md", "# Contributing")
        self.write("docs/README.md", "# Docs\n\n| Install | [i](usage/install.md) |\n| Design | [a](internals/architecture.md) |")
        self.write("docs/usage/README.md", "# Usage\n\n- [Install](install.md)")
        self.write("docs/usage/install.md", "# Install\n\n## Set up\n\nRun it.")
        self.write("docs/reference/README.md", "# Reference")
        self.write("docs/internals/README.md", "# Internals")
        self.write("docs/internals/architecture.md", "# Architecture")
        self.write("docs/internals/adrs/README.md", "# ADRs")
        (self.root / "docs/assets").mkdir()

    def write(self, path, text):
        target = self.root / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8")

    def run_check(self):
        run = subprocess.run([sys.executable, CHECK, self.root], capture_output=True, text=True)
        self.assertEqual("", run.stderr)
        return run.returncode, run.stdout

    def assert_error(self, *parts):
        code, out = self.run_check()
        self.assertEqual(1, code, out)
        self.assertTrue(any(l.startswith("ERROR") and all(p in l for p in parts) for l in out.splitlines()), out)

    def test_accepts_a_conforming_tree(self):
        code, out = self.run_check()
        self.assertEqual((0, "0 errors, 0 warnings\n"), (code, out))

    def test_reports_a_missing_skeleton_path(self):
        (self.root / "CONTRIBUTING.md").unlink()
        self.assert_error("CONTRIBUTING.md", "missing")

    def test_reports_a_stray_file_in_docs(self):
        self.write("docs/design-audit.md", "# Audit")
        self.assert_error("docs/design-audit.md", "belong")

    def test_warns_about_a_page_over_the_limit_without_failing(self):
        self.write("docs/usage/install.md", "word " * 1001)
        code, out = self.run_check()
        self.assertEqual(0, code)
        self.assertIn("WARN  docs/usage/install.md: 1001 words of prose, limit 1000", out)

    def test_code_tables_and_comments_are_not_prose(self):
        filler = "word " * 600
        self.write("docs/usage/install.md", f"# I\n\n```sh\n{filler}\n```\n\n| {filler} |\n\n<!-- {filler} -->")
        self.assertEqual((0, "0 errors, 0 warnings\n"), self.run_check())

    def test_superseded_adrs_have_no_limit(self):
        self.write("docs/internals/adrs/README.md", "# ADRs\n\n[1](0001-a.md)")
        for status, warned in (("Accepted", True), ("Superseded by 0002", False)):
            with self.subTest(status):
                self.write("docs/internals/adrs/0001-a.md", f"# A\n\n- **Status**: {status}\n\n" + "word " * 501)
                self.assertEqual(warned, "limit 500" in self.run_check()[1])

    def test_reports_a_page_missing_from_the_map(self):
        self.write("docs/usage/backups.md", "# Backups")
        self.assert_error("docs/usage/backups.md", "coverage map")

    def test_reports_a_page_with_two_map_rows(self):
        self.write("docs/README.md", "| A | [i](usage/install.md) |\n| B | [i](usage/install.md) |\n| C | [a](internals/architecture.md) |")
        self.assert_error("docs/usage/install.md", "2 rows")

    def test_reports_a_subject_split_between_sections(self):
        self.write("docs/internals/install.md", "# Install internals")
        self.assert_error("docs/internals/install.md", "docs/usage/install.md")

    def test_reports_broken_links_figures_and_anchors(self):
        self.write("docs/usage/install.md", "# Install\n\n[a](gone.md)")
        self.assert_error("docs/usage/install.md", "gone.md")
        self.write("docs/usage/install.md", "# Install\n\n![a](../assets/gone.png)")
        self.assert_error("docs/usage/install.md", "gone.png")
        self.write("docs/usage/install.md", "# Install\n\n[a](../../README.md#nope)")
        self.assert_error("docs/usage/install.md", "#nope")

    def test_resolves_github_style_anchors(self):
        self.write("CONTRIBUTING.md", "# C\n\n## `make install` & friends\n\n## Same\n\n## Same\n\n"
                   "[a](#make-install--friends) [b](#same-1) [c](docs/usage/install.md#set-up)")
        self.assertEqual((0, "0 errors, 0 warnings\n"), self.run_check())

    def test_ignores_links_inside_code(self):
        self.write("CONTRIBUTING.md", "# C\n\n`[a](gone.md)`\n\n```md\n[a](gone.md)\n```")
        self.assertEqual(0, self.run_check()[0])

    def test_reports_an_unused_figure(self):
        self.write("docs/assets/.gitkeep", "")
        self.assertEqual(0, self.run_check()[0])
        self.write("docs/assets/old.png", "")
        self.assert_error("docs/assets/old.png", "unused")

    def test_accepts_the_editable_source_of_a_used_figure(self):
        self.write("docs/assets/net.svg", "")
        self.write("docs/assets/net.drawio", "")
        self.write("docs/usage/install.md", "# I\n\n![Network](../assets/net.svg)")
        self.assertEqual(0, self.run_check()[0])

    def test_reports_adr_gaps_and_unlisted_adrs(self):
        self.write("docs/internals/adrs/0002-b.md", "# 0002. B\n\n- **Status**: Accepted")
        self.assert_error("0002-b.md", "expected 0001")
        self.assert_error("0002-b.md", "adrs/README.md")

    def html_page(self, sources="docs/usage/install.md", body=""):
        self.write("docs/README.md", (self.root / "docs/README.md").read_text() + "\n| Demo | [p](html/demo.html) |")
        self.write("docs/html/demo.html", PAGE.format(sources=sources, body=body))

    def test_accepts_a_self_contained_html_page(self):
        self.html_page(body='<a href="https://example.com">x</a><img src="data:image/png;base64,AA" alt="x">')
        self.assertEqual((0, "0 errors, 0 warnings\n"), self.run_check())

    def test_reports_an_html_page_that_loads_files(self):
        for body in ('<script src="https://cdn.x/a.js"></script>', "<style>@import 'a.css';</style>",
                     '<link rel="stylesheet" href="a.css">', "<style>a{background:url(b.png)}</style>"):
            with self.subTest(body):
                self.html_page(body=body)
                self.assert_error("demo.html", "loads")

    def test_reports_template_text_left_in_an_html_page(self):
        self.html_page(body="<h1>{{Title}}</h1>")
        self.assert_error("demo.html", "{{Title}}")

    def test_accepts_a_code_file_as_a_source(self):
        self.write("src/importer.py", "")
        self.html_page(sources="docs/usage/install.md src/importer.py")
        self.assertEqual((0, "0 errors, 0 warnings\n"), self.run_check())

    def test_reports_a_contents_link_to_a_missing_screen(self):
        self.html_page(body='<a href="#steps">Steps</a><section id="steps"></section>')
        self.assertEqual(0, self.run_check()[0])
        self.html_page(body='<a href="#gone">Steps</a><section id="steps"></section>')
        self.assert_error("demo.html", "gone")

    def test_reports_missing_or_unknown_sources(self):
        self.html_page(sources="")
        self.assert_error("demo.html", "docs-sources")
        self.html_page(sources="docs/usage/gone.md")
        self.assert_error("demo.html", "docs/usage/gone.md")

    def test_warns_when_a_source_was_committed_after_the_html_page(self):
        self.html_page()
        env = dict(os.environ, GIT_AUTHOR_NAME="t", GIT_AUTHOR_EMAIL="t@t", GIT_COMMITTER_NAME="t", GIT_COMMITTER_EMAIL="t@t")

        def commit(date):
            for args in (["add", "."], ["-c", "commit.gpgsign=false", "commit", "-qm", "x"]):
                subprocess.run(["git", "-C", self.root, *args], check=True, env=dict(env, GIT_COMMITTER_DATE=date))

        subprocess.run(["git", "init", "-q", self.root], check=True)
        commit("2026-01-01T00:00:00Z")
        self.write("docs/usage/install.md", "# Install\n\nChanged.")
        commit("2026-01-02T00:00:00Z")
        code, out = self.run_check()
        self.assertEqual(0, code)
        self.assertIn("WARN  docs/html/demo.html: docs/usage/install.md changed after it", out)


if __name__ == "__main__":
    unittest.main()
