"""Wave 3 tests: semantic safeguards, evidence matrix, packet integrity."""
import json
from pathlib import Path
import unittest

HERE = Path(__file__).resolve().parent
PHENO = HERE.parents[1]
W3 = PHENO / "reports/multi-crop-ontology-quality-wave3"
import semantic_safeguards as ss  # noqa


class SafeguardTests(unittest.TestCase):
    def test_synthetic_fixtures(self):
        for name, pkt, expected in ss.synthetic_cases():
            self.assertEqual(ss.assess(pkt)["veto"], expected, name)

    def test_matrix_48_and_no_candidate_equiv_veto(self):
        m = json.loads((W3 / "REVIEWED-EVIDENCE-MATRIX.json").read_text(encoding="utf-8"))
        self.assertEqual(m["pairs"], 48)
        self.assertEqual(m["candidate_equiv_safeguard_vetoes"], [])
        quarantined = [r for r in m["rows"] if r["quarantined_negative_control"]]
        self.assertEqual(len(quarantined), 17)

    def test_packets_reviewer_fields_empty(self):
        for f in (W3 / "packets").glob("*.json"):
            p = json.loads(f.read_text(encoding="utf-8"))
            rd = p["reviewer_decision"]
            self.assertIsNone(rd["decision"], f.name)
            self.assertIsNone(rd["reviewer_identity"], f.name)
            self.assertIsNone(rd["review_date"], f.name)

    def test_packet_generation_deterministic(self):
        import decision_packet as dp
        doc = json.loads((PHENO / "external-sources/rice-co320/candidate-reconciliation.json").read_text(encoding="utf-8"))
        cand = doc["candidates"][0]
        drift = {}
        a = dp.build_packet("CO_320", cand, drift)
        b = dp.build_packet("CO_320", cand, drift)
        self.assertEqual(a, b)
        self.assertEqual(dp.packet_md(a), dp.packet_md(b))

    def test_readiness_never_approved(self):
        r = json.loads((W3 / "REVIEW-READINESS.json").read_text(encoding="utf-8"))
        self.assertEqual(len(r["rows"]), 48)
        self.assertFalse(any(x["independently_approved"] for x in r["rows"]))
        self.assertTrue(all(x["rights_review_required"] for x in r["rows"]))

    def test_dossiers_cover_nine(self):
        idx = json.loads((W3 / "DOSSIER-INDEX.json").read_text(encoding="utf-8"))
        self.assertEqual(len(idx["dossiers"]), 9)
        for d in idx["dossiers"]:
            self.assertTrue((W3 / "dossiers" / d["dossier"]).is_file(), d["dossier"])


if __name__ == "__main__":
    unittest.main()
