"""Offline checks for the Mission 048 workbook registry (no workbook files needed)."""
import json
from pathlib import Path
import unittest

HERE = Path(__file__).resolve().parent
PHENO = HERE.parents[1]
REG = json.loads((HERE / "WORKBOOK-REGISTRY.json").read_text(encoding="utf-8"))
BY = {e["code"]: e for e in REG["entries"]}

# Pins established before Mission 048 (CO358-001 manifest on main; Mission 047 PR #61 pins)
PRIOR_PINS = {
    "CO_358": ("58e9c89e6c48561e3ebc23c8351b3779d26ea0e1e18176ccd6164db13560d7ee", 561, 178, 420, 186),
    "CO_321": ("03664c69f6caf13ec0fee755ad42c959874187998c71de4354bba410c56b6688", 519, 354, 365, 139),
    "CO_322": ("2410794000c65c047ca0aa06912566ad3e69a61e0e89df438bf65d44bf6d40af", 368, 212, 261, 85),
}


class RegistryTests(unittest.TestCase):
    def test_38_workbooks(self):
        self.assertEqual(REG["workbooks_found"], 38)
        self.assertEqual(len(REG["entries"]), 38)
        self.assertEqual(len(BY), 38)

    def test_single_internal_export_provenance(self):
        self.assertEqual(REG["summary"]["internal_created_values"], ["2025-04-10T16:59:21Z"])
        self.assertEqual(REG["summary"]["internal_creators"], ["openpyxl"])
        for e in REG["entries"]:
            self.assertEqual(e["doc_props"].get("creator"), "openpyxl", e["code"])
            self.assertEqual(e["doc_props"].get("created"), "2025-04-10T16:59:21Z", e["code"])

    def test_prior_pins_match(self):
        for code, (sha, variables, traits, methods, scales) in PRIOR_PINS.items():
            e = BY[code]
            self.assertEqual(e["sha256"], sha, code)
            self.assertEqual((e["variables"], e["traits"], e["methods"], e["scales"]),
                             (variables, traits, methods, scales), code)
        cotton = json.loads((PHENO / "external-sources/cotton-co358/manifest.json").read_text(encoding="utf-8"))
        self.assertEqual(BY["CO_358"]["sha256"], cotton["source"]["original_sha256"])

    def test_anomalies_flagged_not_hidden(self):
        self.assertEqual(REG["summary"]["empty_worksheet"], ["CO_369"])
        self.assertTrue(BY["CO_369"]["empty_worksheet"])
        self.assertEqual(BY["CO_331"]["id_pattern_anomaly_count"], 1)
        self.assertEqual(BY["CO_340"]["id_pattern_anomaly_count"], 95)
        self.assertEqual(REG["summary"]["with_definition_conflicts"], {})

    def test_no_byte_match_or_approval_overclaims(self):
        self.assertEqual(REG["summary"]["no_upstream_repo"],
                         ["CO_333", "CO_348", "CO_356", "CO_357", "CO_374"])
        for e in REG["entries"]:
            v = e["verdicts"]
            self.assertTrue(v["byte_identical_to_upstream_release"].startswith("not_verifiable"), e["code"])
            self.assertFalse(any(v["approvals"].values()), e["code"])
            self.assertIn("CC BY 4.0", v["rights_project_claim"])
            if e["upstream_observed"]["github_repo"]:
                self.assertEqual(v["upstream_identity"], "repo_found", e["code"])


if __name__ == "__main__":
    unittest.main()
