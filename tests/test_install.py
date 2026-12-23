import importlib.util
from pathlib import Path
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("installer", ROOT / "tools/install.py")
installer = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(installer)


class InstallTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.project = self.root / "project"
        self.project.mkdir()

    def test_preview_makes_no_changes(self):
        result = installer.install(self.project, "cezar")
        self.assertEqual(len(result), 3)
        self.assertTrue(all(action == "create" for _, action in result))
        self.assertEqual(list(self.project.iterdir()), [])

    def test_all_supported_locations_and_repeat(self):
        for target, folder in installer.TARGETS.items():
            with self.subTest(target=target):
                result = installer.install(self.project, target, True)
                self.assertTrue(all(action == "create" for _, action in result))
                for name in installer.SKILLS:
                    installed = self.project / folder / name
                    self.assertEqual(installer.fingerprint(installed),
                                     installer.fingerprint(ROOT / "skills" / name))
                result = installer.install(self.project, target, True)
                self.assertTrue(all(action == "unchanged" for _, action in result))

    def test_existing_unrelated_skill_unchanged(self):
        target = self.project / ".ai/skills/my-existing-skill"
        target.mkdir(parents=True)
        existing = target / "SKILL.md"
        existing.write_text("A project-specific skill\n")
        installer.install(self.project, "cezar", True)
        self.assertEqual(existing.read_text(), "A project-specific skill\n")

    def test_conflict_stops_before_any_other_write(self):
        target = self.project / ".ai/skills/skill-evolution"
        target.mkdir(parents=True)
        existing = target / "SKILL.md"
        existing.write_text("A locally customized skill\n")
        with self.assertRaises(installer.InstallError):
            installer.install(self.project, "cezar", True)
        self.assertEqual(existing.read_text(), "A locally customized skill\n")
        self.assertFalse((target.parent / "continuous-learning").exists())
        self.assertFalse((target.parent / "knowledge-curator").exists())

    def test_partial_install_is_not_overwritten(self):
        target = self.project / ".agents/skills/continuous-learning"
        target.mkdir(parents=True)
        (target / "unrelated.md").write_text("keep")
        with self.assertRaises(installer.InstallError):
            installer.install(self.project, "agents", True)
        self.assertEqual((target / "unrelated.md").read_text(), "keep")

    def test_symlink_ancestor_rejected(self):
        outside = self.root / "other-owner"
        outside.mkdir()
        (self.project / ".ai").symlink_to(outside, target_is_directory=True)
        with self.assertRaises(installer.InstallError):
            installer.install(self.project, "cezar", True)
        self.assertEqual(list(outside.iterdir()), [])

    def test_symlink_skill_rejected(self):
        outside = self.root / "other-owner"
        outside.mkdir()
        target = self.project / ".ai/skills"
        target.mkdir(parents=True)
        (target / "continuous-learning").symlink_to(outside, target_is_directory=True)
        with self.assertRaises(installer.InstallError):
            installer.install(self.project, "cezar", True)
        self.assertEqual(list(outside.iterdir()), [])

    def test_symlink_inside_existing_skill_rejected(self):
        installer.install(self.project, "cezar", True)
        outside = self.root / "secret.txt"
        outside.write_text("synthetic private data")
        destination = self.project / ".ai/skills/continuous-learning/injected.txt"
        destination.symlink_to(outside)
        with self.assertRaises(installer.InstallError):
            installer.install(self.project, "cezar", True)

    def test_missing_project_rejected(self):
        missing = self.root / "missing"
        with self.assertRaises(installer.InstallError):
            installer.install(missing, "cezar", True)
        self.assertFalse(missing.exists())

    def test_non_directory_skill_root_rejected(self):
        (self.project / ".ai").write_text("not a directory")
        with self.assertRaises(installer.InstallError):
            installer.install(self.project, "cezar", True)
        self.assertEqual((self.project / ".ai").read_text(), "not a directory")


if __name__ == "__main__":
    unittest.main()
