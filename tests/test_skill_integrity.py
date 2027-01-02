import re
import subprocess
import unittest
from pathlib import Path
from ideaforge_knowledge import __version__ as pkg_version

ROOT = Path(__file__).resolve().parent.parent
LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")


class SkillIntegrityTests(unittest.TestCase):
    def test_version_consistency(self):
        skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
        match = re.search(r"^version:\s*(\S+)\s*$", skill, re.M)
        self.assertIsNotNone(match, "SKILL.md must declare version in frontmatter")
        version = match.group(1)
        self.assertEqual(version, pkg_version)
        self.assertIn(f"Version {version}", readme)
        self.assertIn(f"## {version}", changelog)

    def test_active_markdown_links_resolve(self):
        docs = [
            ROOT / "SKILL.md",
            ROOT / "README.md",
            ROOT / "tests" / "README.md",
            *sorted((ROOT / "references").glob("*.md")),
        ]
        broken = []
        for doc in docs:
            text = doc.read_text(encoding="utf-8")
            for target in LINK_RE.findall(text):
                if target.startswith(("http://", "https://", "mailto:", "#")):
                    continue
                path_part = target.split("#", 1)[0]
                if not path_part:
                    continue
                resolved = (doc.parent / path_part).resolve()
                if not resolved.exists():
                    broken.append(f"{doc.relative_to(ROOT)} -> {target}")
        self.assertEqual(broken, [], f"Broken local links found: {broken}")

    def test_skill_and_reference_map_cover_all_active_modules(self):
        active = sorted(
            p.name for p in (ROOT / "references").glob("*.md") if p.name != "README.md"
        )
        skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        ref_readme = (ROOT / "references" / "README.md").read_text(encoding="utf-8")
        for name in active:
            self.assertIn(f"references/{name}", skill, f"SKILL.md missing {name}")
            self.assertIn(f"({name})", ref_readme, f"references/README.md missing {name}")

    def test_v13_archive_preserved(self):
        archive = ROOT / "references" / "archive" / "v1.3"
        self.assertTrue(archive.is_dir())
        files = list(archive.glob("*.md"))
        self.assertEqual(len(files), 23)

    def test_historical_benchmarks_and_specs_exist(self):
        for spec in (
            "creative-intelligence-benchmark-v1.0.md",
            "innovation-benchmark-suite-v1.0.md",
            "scenario-tests-v1.0.md",
        ):
            self.assertTrue((ROOT / "tests" / "benchmarks" / spec).is_file(), spec)
        for folder in (
            ROOT / "benchmark-results",
            ROOT / "benchmark-results" / "v1.2",
            ROOT / "benchmark-results" / "v1.3",
        ):
            self.assertTrue((folder / "final-evaluation.md").is_file(), str(folder))
            for idx in range(1, 9):
                self.assertTrue((folder / f"challenge-{idx:02d}.md").is_file(), f"{folder}/challenge-{idx:02d}.md")

    def test_gitignore_protects_private_library_data(self):
        gitignore = (ROOT / ".gitignore").read_text(encoding="utf-8")
        for entry in ("library/sources/*", "library/extracted/*", "library/index/*"):
            self.assertIn(entry, gitignore)
        tracked = subprocess.check_output(["git", "ls-files"], cwd=ROOT, text=True).splitlines()
        leaks = [
            f for f in tracked
            if (f.startswith(("library/sources/", "library/extracted/", "library/index/"))
                or f.endswith((".sqlite", ".sqlite3", ".epub")))
        ]
        self.assertEqual(leaks, [], f"Sensitive/ignored files tracked in git: {leaks}")


if __name__ == "__main__":
    unittest.main()
