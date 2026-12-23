import json
import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).resolve().parent

class MappingEvidenceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.raw = (ROOT / "evidence.json").read_text(encoding="utf-8")
        cls.data = json.loads(cls.raw)

    def test_provenance_is_pinned(self):
        source = self.data["source"]
        self.assertEqual(source["commit_sha1"], "7de27e22a59f855d37c8e03eed4e08b5f12d346d")
        self.assertEqual(source["git_blob_sha1"], "ada3b354d522569164061ef743a6e355bccc9e66")
        self.assertEqual(source["size_bytes"], 25614)
        self.assertRegex(source["sha256"], re.compile(r"^[0-9a-f]{64}$"))
        self.assertEqual(source["integrity_verified_utc_date"], "2026-12-23")
        self.assertEqual(source["ontology_id"], "co_337")
        self.assertEqual(source["format_version"], "1.2")
        self.assertIn(source["commit_sha1"], source["raw_url"])

    def test_sample_preserves_hierarchy_without_equivalence(self):
        sample = self.data["sample"]
        self.assertEqual([r["source_id"] for r in sample], ["CO_337:0000002", "CO_337:0000005", "CO_337:0000009"])
        self.assertEqual([r["target_id"] for r in sample], ["TO:0002616", "TO:0000871", "TO:0000905"])
        self.assertTrue(all(r["source_relation"] == "is_a" for r in sample))
        self.assertEqual([r["scientific_equivalence"] for r in sample], ["unknown", "unknown", "non_equivalent"])
        self.assertTrue(all(r["reason"].strip() for r in sample))

    def test_no_approval_or_content_import(self):
        policy = self.data["policy"]
        self.assertEqual(policy["exact_equivalences_approved"], 0)
        for key in ("source_rights_reviewed", "scientific_reviewed", "imported_ontology_content", "production_authority"):
            self.assertIs(policy[key], False)

    def test_deterministic_json_serialization(self):
        self.assertEqual(self.raw, json.dumps(self.data, indent=2, ensure_ascii=False) + "\n")

if __name__ == "__main__":
    unittest.main()
