import json
from pathlib import Path
import runpy
import shutil
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
API = runpy.run_path(str(ROOT / "scripts/manage.py"))


class RepositoryTests(unittest.TestCase):
    def test_both_complete_client_packages_and_native_sources(self):
        result = API["check_repository"](ROOT)
        self.assertEqual(result["packages"]["codex"]["sourcesPerSkill"], 33)
        self.assertEqual(result["packages"]["claude"]["sourcesPerSkill"], 32)
        self.assertEqual({v["version"] for v in result["packages"].values()}, {result["version"]})

    def test_skill_catalog_matches_each_client(self):
        catalog = (ROOT / "docs/skills.md").read_text(encoding="utf-8")
        for client, count in (("codex", 21), ("claude", 17)):
            package = ROOT / "packages" / client
            names = {file.parent.name for file in (package / "skills").glob("*/SKILL.md")}
            self.assertEqual(len(names), count)
            self.assertIn("shape-design-strategy", names)
            guide = (package / "docs/skills.md").read_text(encoding="utf-8")
            for name in names:
                self.assertIn(f"](../packages/{client}/skills/{name}/SKILL.md)", catalog)
                self.assertIn(f"](../skills/{name}/SKILL.md)", guide)

    def test_wrong_native_client_source_cannot_be_synced(self):
        with tempfile.TemporaryDirectory(prefix="das-wrong-client-") as temporary:
            root = Path(temporary).resolve() / "repository"
            shutil.copytree(ROOT, root, ignore=shutil.ignore_patterns(".git", "__pycache__"))
            path = root / ".claude-plugin/marketplace.json"
            data = json.loads(path.read_text())
            data["plugins"][0]["source"] = "./packages/codex"
            path.write_text(json.dumps(data))
            with self.assertRaisesRegex(ValueError, "Claude marketplace"):
                API["sync"](root)

    def test_client_maintenance_suites(self):
        for client in API["CLIENTS"]:
            result = subprocess.run([sys.executable, "-B", "-m", "unittest", "discover", "-s", "tests", "-v"],
                                    cwd=ROOT / "packages" / client, capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)


if __name__ == "__main__":
    unittest.main()
