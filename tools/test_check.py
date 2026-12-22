"""Tests for tools/check.py. Run: python3 -m unittest discover -s tools -p 'test_*.py'

Each test copies the checker, its settings and the design tokens into a fresh temporary folder
with one small valid piece, plants one fault, runs check.py there, and expects it to fail (or pass).
Fake secrets and paths are built from pieces at run time, so this file itself stays clean for the
checker's own scan of tools/.
"""
import os, shutil, subprocess, sys, tempfile, unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent

PIECE = """---
title: Test piece
date: 2026-01-05
audience: Testers
platforms: [LinkedIn]
status: draft
parts: [post]
music: none
voice: none
---

# Test piece
"""
POST = "# Posts\n\n## LinkedIn\n\nA short post.\n"


class CheckTest(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        shutil.copytree(REPO / "tools", self.tmp / "tools", ignore=shutil.ignore_patterns(
            "__pycache__", "forbidden-names.local.txt", "test_*.py"))
        shutil.copytree(REPO / "design", self.tmp / "design")
        (self.tmp / ".github").mkdir()
        self.piece = self.tmp / "pieces" / "2026-01-05-test"
        self.piece.mkdir(parents=True)
        (self.piece / "piece.md").write_text(PIECE)
        (self.piece / "post.md").write_text(POST)

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def run_check(self, env_extra=None, args=()):
        env = {k: v for k, v in os.environ.items()
               if k not in ("MEDIA_FORBIDDEN_NAMES", "GITHUB_EVENT_NAME", "GITHUB_REF", "CI")}
        env.update(env_extra or {})
        return subprocess.run([sys.executable, str(self.tmp / "tools/check.py"), *args],
                              capture_output=True, text=True, env=env)

    def add_to_post(self, text):
        (self.piece / "post.md").write_text(POST + "\n" + text + "\n")

    def test_clean_piece_passes(self):
        r = self.run_check()
        self.assertEqual(r.returncode, 0, r.stdout)

    def test_lower_case_multi_word_mark_fails(self):
        self.add_to_post("Draft: do not publish yet.")
        r = self.run_check()
        self.assertEqual(r.returncode, 1)
        self.assertIn("DO NOT PUBLISH", r.stdout)

    def test_mixed_case_internal_only_fails(self):
        self.add_to_post("Internal Only")
        self.assertEqual(self.run_check().returncode, 1)

    def test_lower_case_private_as_a_word_passes(self):
        self.add_to_post("Private models connected to their own tools.")
        self.assertEqual(self.run_check().returncode, 0)

    def test_secret_in_tools_fails(self):
        token = "gh" + "p_" + "A" * 30
        (self.tmp / "tools" / "helper.py").write_text(f'TOKEN = "{token}"\n')
        r = self.run_check()
        self.assertEqual(r.returncode, 1)
        self.assertIn("tools/helper.py", r.stdout)

    def test_local_path_in_github_folder_fails(self):
        path = "/" + "Users" + "/someone/dev/x"
        (self.tmp / ".github" / "notes.yml").write_text(f"path: {path}\n")
        r = self.run_check()
        self.assertEqual(r.returncode, 1)
        self.assertIn(".github/notes.yml", r.stdout)

    def test_empty_names_list_only_warns_on_pull_request(self):
        r = self.run_check({"GITHUB_EVENT_NAME": "pull_request", "GITHUB_REF": "refs/pull/1/merge"})
        self.assertEqual(r.returncode, 0, r.stdout)
        self.assertIn("names check skipped", r.stdout)

    def test_empty_names_list_fails_on_push_to_main(self):
        r = self.run_check({"GITHUB_EVENT_NAME": "push", "GITHUB_REF": "refs/heads/main"})
        self.assertEqual(r.returncode, 1)
        self.assertIn("forbidden-names list is empty", r.stdout)

    def test_empty_names_list_fails_with_require_names(self):
        self.assertEqual(self.run_check(args=["--require-names"]).returncode, 1)

    def test_names_list_on_push_to_main_passes_and_catches_a_name(self):
        env = {"GITHUB_EVENT_NAME": "push", "GITHUB_REF": "refs/heads/main",
               "MEDIA_FORBIDDEN_NAMES": "Example Bank Plc"}
        self.assertEqual(self.run_check(env).returncode, 0)
        self.add_to_post("We worked with example bank plc.")
        r = self.run_check(env)
        self.assertEqual(r.returncode, 1)
        self.assertNotIn("example bank", r.stdout.lower())

    def test_long_name_in_date_field_is_never_printed_even_in_part(self):
        piece = (self.piece / "piece.md").read_text().replace("date: 2026-01-05", "date: Example Bank Plc")
        (self.piece / "piece.md").write_text(piece)
        r = self.run_check({"MEDIA_FORBIDDEN_NAMES": "Example Bank Plc"})
        self.assertEqual(r.returncode, 1)
        self.assertIn("is not a date", r.stdout)
        out = r.stdout.lower()
        for fragment in ("example", "bank", "plc", "exampl"):
            self.assertNotIn(fragment, out)

    def assert_name_never_printed(self, old, new, expect, names="Example Bank Plc"):
        piece = (self.piece / "piece.md").read_text().replace(old, new)
        (self.piece / "piece.md").write_text(piece)
        r = self.run_check({"MEDIA_FORBIDDEN_NAMES": names})
        self.assertEqual(r.returncode, 1, r.stdout)
        self.assertIn(expect, r.stdout)
        for fragment in ("example", "bank", "plc", "exampl"):
            self.assertNotIn(fragment, r.stdout.lower())

    def test_name_wrapped_onto_a_second_header_line_in_date_is_never_printed(self):
        self.assert_name_never_printed("date: 2026-01-05", "date: Example\n  Bank Plc", "is not a date")

    def test_name_wrapped_onto_a_second_header_line_in_status_is_never_printed(self):
        self.assert_name_never_printed("status: draft", "status: Example\n  Bank Plc", "status '[redacted]'")

    def test_name_wrapped_onto_a_second_header_line_in_platforms_is_never_printed(self):
        self.assert_name_never_printed("platforms: [LinkedIn]", "platforms: [LinkedIn, Example\n Bank Plc]",
                                       "platforms names [redacted]")

    def test_near_name_in_date_field_is_never_printed_even_in_part(self):
        # "xExample Bank Plc" is not the whole-word name, so only the date rule keeps it out.
        self.assert_name_never_printed("date: 2026-01-05", "date: xExample Bank Plc", "is not a date")

    def test_every_declared_platform_needs_a_heading(self):
        piece = (self.piece / "piece.md").read_text().replace("platforms: [LinkedIn]", "platforms: [LinkedIn, YouTube]")
        (self.piece / "piece.md").write_text(piece)
        r = self.run_check()
        self.assertEqual(r.returncode, 1)
        self.assertIn("no '## YouTube' heading", r.stdout)
        self.add_to_post("## YouTube\n\nA description.")
        self.assertEqual(self.run_check().returncode, 0)

    def test_music_without_post_md_fails(self):
        piece = (self.piece / "piece.md").read_text().replace("parts: [post]", "parts: [article]").replace(
            "music: none", 'music: "A tune" by Someone, CC BY 4.0')
        (self.piece / "piece.md").write_text(piece)
        (self.piece / "article.md").write_text("# An article\n")
        (self.piece / "post.md").unlink()
        r = self.run_check()
        self.assertEqual(r.returncode, 1)
        self.assertIn("needs post.md with a 'Music:' credit line", r.stdout)

    def test_name_split_by_svg_markup_is_found(self):
        (self.piece / "cover.svg").write_text(
            '<svg xmlns="http://www.w3.org/2000/svg"><text><tspan>Example</tspan><tspan>Co</tspan></text></svg>')
        r = self.run_check({"MEDIA_FORBIDDEN_NAMES": "ExampleCo"})
        self.assertEqual(r.returncode, 1)
        self.assertIn("cover.svg: a name from the forbidden list appears", r.stdout)

    def test_name_split_by_markdown_bold_is_found(self):
        self.add_to_post("We worked with **Example**Co last year.")
        r = self.run_check({"MEDIA_FORBIDDEN_NAMES": "ExampleCo"})
        self.assertEqual(r.returncode, 1)
        self.assertIn("a name from the forbidden list appears", r.stdout)

    def test_separate_words_are_not_joined_into_a_name(self):
        self.add_to_post("An example. Co-workers welcome.")
        self.assertEqual(self.run_check({"MEDIA_FORBIDDEN_NAMES": "ExampleCo"}).returncode, 0)

    def test_name_in_tools_file_is_found(self):
        (self.tmp / "tools" / "notes.md").write_text("Made for ExampleCo.\n")
        r = self.run_check({"MEDIA_FORBIDDEN_NAMES": "ExampleCo"})
        self.assertEqual(r.returncode, 1)
        self.assertIn("tools/notes.md", r.stdout)

    def test_names_are_redacted_from_every_printed_line(self):
        piece = (self.piece / "piece.md").read_text().replace("status: draft", "status: ExampleCo")
        (self.piece / "piece.md").write_text(piece)
        (self.piece / "exampleco-notes.png").write_bytes(b"x")
        r = self.run_check({"MEDIA_FORBIDDEN_NAMES": "ExampleCo"})
        self.assertEqual(r.returncode, 1)
        self.assertNotIn("exampleco", (r.stdout + r.stderr).lower())
        self.assertIn("[redacted]", r.stdout)
        self.assertIn("appears in this file or folder name", r.stdout)

    def test_adjacent_html_paragraphs_do_not_join(self):
        (self.piece / "notes.html").write_text("<p>Example</p><p>Co</p><div>Example</div><br>Co<li>Example</li><li>Co</li>")
        self.assertEqual(self.run_check({"MEDIA_FORBIDDEN_NAMES": "ExampleCo"}).returncode, 0)

    def test_svg_text_in_separately_positioned_tspans_does_not_join(self):
        (self.piece / "cover.svg").write_text(
            '<svg xmlns="http://www.w3.org/2000/svg"><text x="10" y="20"><tspan x="10" dy="0">Example</tspan>'
            '<tspan x="10" dy="40">Co</tspan></text><text x="0" y="90">Example</text><text x="0" y="99">Co</text></svg>')
        self.assertEqual(self.run_check({"MEDIA_FORBIDDEN_NAMES": "ExampleCo"}).returncode, 0)

    def test_inline_html_tags_still_join(self):
        (self.piece / "notes.html").write_text("<p>We met <strong>Example</strong><em>Co</em> and <a href='#'>Exam</a><span>pleCo</span>.</p>")
        r = self.run_check({"MEDIA_FORBIDDEN_NAMES": "ExampleCo"})
        self.assertEqual(r.returncode, 1)
        self.assertIn("notes.html: a name from the forbidden list appears", r.stdout)

    def test_name_split_by_inline_html_in_markdown_is_found(self):
        self.add_to_post("We worked with <b>Exam</b>pleCo last year.")
        r = self.run_check({"MEDIA_FORBIDDEN_NAMES": "ExampleCo"})
        self.assertEqual(r.returncode, 1)
        self.assertIn("post.md: a name from the forbidden list appears", r.stdout)

    def test_block_html_in_markdown_does_not_join(self):
        self.add_to_post("Example<br>Co and <p>Example</p><p>Co</p>")
        self.assertEqual(self.run_check({"MEDIA_FORBIDDEN_NAMES": "ExampleCo"}).returncode, 0)

    def test_names_split_by_markup_are_redacted_from_printed_lines(self):
        for value in ("**Exam**pleCo", "<b>Exam</b>pleCo", "`Exam`ple<i>Co</i>"):
            with self.subTest(value=value):
                piece = PIECE.replace("status: draft", f"status: {value}")
                (self.piece / "piece.md").write_text(piece)
                r = self.run_check({"MEDIA_FORBIDDEN_NAMES": "ExampleCo"})
                self.assertEqual(r.returncode, 1)
                out = r.stdout + r.stderr
                self.assertNotIn(value, out)
                self.assertNotIn("exam", out.lower())
                self.assertNotIn("pleco", out.lower())
                # piece.md holds the name, so every header value in the piece's messages is redacted.
                self.assertIn("2026-01-05-test: status '[redacted]' is not one of", r.stdout)

    def test_line_with_a_name_split_by_markup_is_hidden_after_the_file_name(self):
        (self.piece / "cover.svg").write_text(
            '<svg xmlns="http://www.w3.org/2000/svg"><rect fill="**Exam**pleCo"/></svg>')
        r = self.run_check({"MEDIA_FORBIDDEN_NAMES": "ExampleCo"})
        self.assertEqual(r.returncode, 1)
        self.assertNotIn("exam", r.stdout.lower())
        self.assertIn("pieces/2026-01-05-test/cover.svg: [redacted] (this line held a forbidden name split by markup",
                      r.stdout)

    def test_markdown_lines_do_not_join(self):
        self.add_to_post("Example\nCo\n\nExample\n\nCo")
        self.assertEqual(self.run_check({"MEDIA_FORBIDDEN_NAMES": "ExampleCo"}).returncode, 0)

    def test_html_and_svg_in_tools_are_scanned(self):
        (self.tmp / "tools" / "preview.html").write_text("<p>Made for ExampleCo</p>")
        (self.tmp / "tools" / "badge.svg").write_text(
            '<svg xmlns="http://www.w3.org/2000/svg"><text><tspan>Example</tspan><tspan>Co</tspan></text></svg>')
        (self.tmp / "tools" / "sub").mkdir()
        (self.tmp / "tools" / "sub" / "check-config.json").write_text('{"note": "ExampleCo"}')
        r = self.run_check({"MEDIA_FORBIDDEN_NAMES": "ExampleCo"})
        self.assertEqual(r.returncode, 1)
        self.assertIn("tools/preview.html", r.stdout)
        self.assertIn("tools/badge.svg", r.stdout)
        self.assertIn("tools/sub/check-config.json", r.stdout)

    def test_redaction_covers_spaces_hyphens_and_dots(self):
        piece = (self.piece / "piece.md").read_text().replace("status: draft", "status: Example  Co")
        (self.piece / "piece.md").write_text(piece)
        (self.piece / "Example-Co.mp4").write_bytes(b"x")
        r = self.run_check({"MEDIA_FORBIDDEN_NAMES": "Example Co"})
        self.assertEqual(r.returncode, 1)
        out = r.stdout.lower()
        for leaked in ("example  co", "example-co", "example co"):
            self.assertNotIn(leaked, out)
        self.assertIn("[redacted].mp4", r.stdout)
        self.assertIn("appears in this file or folder name", r.stdout)

if __name__ == "__main__":
    unittest.main()
