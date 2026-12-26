import tempfile
import unittest
from pathlib import Path

from prompt_skills.cli import SKILLS, install, main


class InstallTests(unittest.TestCase):
    def test_installs_both_skills_with_frontmatter(self):
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp) / "skills"
            written = install(dest)
            self.assertEqual(sorted(p.name for p in written), sorted(SKILLS))
            for name in SKILLS:
                text = (dest / name / "SKILL.md").read_text(encoding="utf-8")
                self.assertTrue(text.startswith("---\nname: " + name + "\n"))

    def test_refuses_to_overwrite_without_force(self):
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp)
            install(dest)
            with self.assertRaises(FileExistsError):
                install(dest)
            install(dest, force=True)

    def test_cli_install_and_list(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(main(["install", "--dir", tmp]), 0)
            self.assertTrue((Path(tmp) / "prompt-debate" / "SKILL.md").is_file())
            self.assertEqual(main(["install", "--dir", tmp]), 1)
            self.assertEqual(main(["list"]), 0)


if __name__ == "__main__":
    unittest.main()
