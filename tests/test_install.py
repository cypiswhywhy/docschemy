import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).parent.parent


class Install(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.source = Path(tmp.name, "repo skills")
        self.installed = Path(tmp.name, "home/.claude/skills")
        self.write(self.source / "alpha/SKILL.md", "alpha v1")
        self.write(self.source / "alpha/extra/helper.py", "helper")
        self.write(self.source / "beta/SKILL.md", "beta v1")

    def write(self, path, text):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")

    def install(self):
        run = subprocess.run(
            ["make", "--no-print-directory", "install", f"REPO_SKILLS_DIR={self.source}", f"CLAUDE_SKILLS_DIR={self.installed}"],
            cwd=REPO, capture_output=True, text=True)
        self.assertEqual((0, ""), (run.returncode, run.stderr))
        return run.stdout.splitlines()

    def test_installed_skills_survive_deleting_the_repo(self):
        out = self.install()
        shutil.rmtree(self.source)
        self.assertEqual("alpha v1", (self.installed / "alpha/SKILL.md").read_text())
        self.assertEqual("helper", (self.installed / "alpha/extra/helper.py").read_text())
        self.assertEqual(["installed: alpha", "installed: beta", "2 installed, 0 updated, 0 unchanged, 0 skipped"], out)

    def test_reports_only_the_changed_skill_as_updated(self):
        self.install()
        self.write(self.source / "alpha/SKILL.md", "alpha v2")
        self.assertEqual(["updated: alpha", "unchanged: beta", "0 installed, 1 updated, 1 unchanged, 0 skipped"], self.install())
        self.assertEqual("alpha v2", (self.installed / "alpha/SKILL.md").read_text())

    def test_a_file_deleted_from_the_repo_disappears_from_the_copy(self):
        self.install()
        (self.source / "alpha/extra/helper.py").unlink()
        self.assertIn("updated: alpha", self.install())
        self.assertFalse((self.installed / "alpha/extra/helper.py").exists())

    def test_replaces_a_link_to_this_repo_with_a_copy(self):
        self.installed.mkdir(parents=True)
        (self.installed / "alpha").symlink_to(self.source / "alpha")
        self.assertIn("updated: alpha", self.install())
        self.assertFalse((self.installed / "alpha").is_symlink())
        self.assertEqual("alpha v1", (self.source / "alpha/SKILL.md").read_text())

    def test_leaves_a_skill_from_elsewhere_alone(self):
        self.write(self.installed / "alpha/SKILL.md", "someone else's")
        (self.installed / "beta").symlink_to("/nowhere/beta")
        out = self.install()
        self.assertEqual("someone else's", (self.installed / "alpha/SKILL.md").read_text())
        self.assertTrue((self.installed / "beta").is_symlink())
        self.assertRegex(out[0], "^SKIPPED: alpha")
        self.assertRegex(out[1], "^SKIPPED: beta")

    def test_leaves_a_copy_edited_by_hand_alone(self):
        self.install()
        self.write(self.installed / "alpha/SKILL.md", "my edit")
        self.write(self.source / "alpha/SKILL.md", "alpha v2")
        self.assertRegex(self.install()[0], "^SKIPPED: alpha.*edited")
        self.assertEqual("my edit", (self.installed / "alpha/SKILL.md").read_text())

    def test_python_cache_is_neither_copied_nor_an_edit(self):
        self.write(self.source / "alpha/__pycache__/a.pyc", "cache")
        self.install()
        self.assertFalse((self.installed / "alpha/__pycache__").exists())
        self.write(self.installed / "alpha/__pycache__/a.pyc", "cache")
        self.assertIn("unchanged: alpha", self.install())


if __name__ == "__main__":
    unittest.main()
