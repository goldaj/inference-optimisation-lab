"""Repository contracts: keep active documentation and example manifests honest."""
import json
import re
import unittest
from pathlib import Path
from urllib.parse import unquote

from lab.scripts.audit_experiment import audit_study, load_study

ROOT = Path(__file__).resolve().parents[1]
CONFIG = ROOT / "lab" / "config"


class RepositoryContractTests(unittest.TestCase):
    def test_local_markdown_links_resolve(self):
        for doc in ROOT.rglob("*.md"):
            if ".git" in doc.parts:
                continue
            for link in re.findall(r"\[[^\]\n]+\]\(([^)\s]+)\)", doc.read_text(encoding="utf-8")):
                if "://" in link or link.startswith(("mailto:", "#")):
                    continue
                target = unquote(link.split("#", 1)[0])
                with self.subTest(doc=str(doc.relative_to(ROOT)), link=link):
                    self.assertTrue((doc.parent / target).exists())

    def test_templates_are_not_executable(self):
        for name in ("experiment.example.json", "companion-policy.example.json"):
            with self.subTest(name=name):
                template = json.loads((CONFIG / name).read_text(encoding="utf-8"))
                self.assertEqual("template_not_runnable", template["status"])
        template = json.loads((CONFIG / "experiment.example.json").read_text(encoding="utf-8"))
        self.assertEqual(2, template["study_audit"]["schema_version"])
        self.assertEqual("candidate_not_frozen", template["study_audit"]["status"])
        self.assertEqual("REPLACE_ME", template["study_audit"]["max_observer_cpu_pct"])

    def test_versioned_fixture_is_explicitly_fictitious(self):
        fixture = load_study(CONFIG / "study-audit.synthetic.json")
        self.assertEqual("synthetic", fixture["protocol"]["origin"])
        result = audit_study(fixture)
        self.assertEqual("NOT_ADMISSIBLE", result["decision"])
        self.assertIn("SYNTHETIC_NOT_EMPIRICAL_EVIDENCE", result["problems"])


if __name__ == "__main__":
    unittest.main()
