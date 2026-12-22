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


if __name__ == "__main__":
    unittest.main()
