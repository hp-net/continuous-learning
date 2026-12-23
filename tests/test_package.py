from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
NAMES = {"continuous-learning", "skill-evolution", "knowledge-curator"}
RELATIVE_LINK = re.compile(r"\[[^\]]+\]\(([^\s)]+)(?:\s+\"[^\"]*\")?\)")


class PackageTests(unittest.TestCase):
    def test_skill_names_and_minimal_frontmatter(self):
        paths = list((ROOT / "skills").glob("*/SKILL.md"))
        self.assertEqual({p.parent.name for p in paths}, NAMES)
        for path in paths:
            with self.subTest(path=path):
                data = path.read_text(encoding="utf-8")
                match = re.match(
                    r"\A---\nname: ([a-z0-9]+(?:-[a-z0-9]+)*)\ndescription: ([^\n]+)\n---\n",
                    data,
                )
                self.assertIsNotNone(match)
                name, description = match.groups()
                self.assertEqual(name, path.parent.name)
                self.assertLessEqual(len(name), 64)
                self.assertLessEqual(len(description), 1024)
                # Our frontmatter deliberately uses YAML plain scalars.
                self.assertNotIn(": ", description)
                self.assertNotIn(" #", description)
                self.assertLessEqual(len(data.splitlines()), 500)

    def test_relative_markdown_links_resolve(self):
        for path in ROOT.rglob("*.md"):
            for link in RELATIVE_LINK.findall(path.read_text(encoding="utf-8")):
                if link.startswith(("https://", "http://", "#", "mailto:")):
                    continue
                target = (path.parent / link.split("#", 1)[0]).resolve()
                self.assertIn(ROOT, [target, *target.parents], (path, link))
                self.assertTrue(target.exists(), (path, link))

    def test_cezar_examples_reference_packaged_skills(self):
        for path in (ROOT / "integrations/cezar").glob("*.yaml"):
            text = path.read_text(encoding="utf-8")
            self.assertRegex(text, r"(?m)^name: [a-z-]+$")
            self.assertRegex(text, r"(?m)^steps:$")
            skill = re.search(r"(?m)^    skill: ([\w-]+)$", text)
            self.assertIsNotNone(skill)
            self.assertIn(skill.group(1), NAMES)
            self.assertIn("{{task}}", text)
            self.assertIn("Do not", text)

    def test_proposal_only_interfaces_are_explicit(self):
        learn = (ROOT / "skills/continuous-learning/SKILL.md").read_text()
        curate = (ROOT / "skills/knowledge-curator/SKILL.md").read_text()
        evolve = (ROOT / "skills/skill-evolution/SKILL.md").read_text()
        self.assertIn("NO_LEARNING", learn)
        self.assertIn("awaiting-approval", learn)
        self.assertIn("Apply nothing", learn)
        self.assertIn("KNOWLEDGE_HEALTHY", curate)
        self.assertIn("Do not edit", curate)
        self.assertIn("explicit user approval", evolve)


if __name__ == "__main__":
    unittest.main()
