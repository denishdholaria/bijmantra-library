#!/usr/bin/env python3
"""Missions 038-043 tests. Run: python -m unittest discover -s scientific-library/phenotyping/knowledge-operations/tests -v"""
import json, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import index as idx, semantics as sem, comparability as comp, catalogue as cat  # noqa: E402

class TestSemantics038_041(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.index = idx.build_index()
    def test_all_profile_members_resolve(self):
        for case in sem.resolve_all(self.index):  # raises if any member missing
            self.assertTrue(case["members"])
    def test_at_least_three_cases_per_mission(self):
        from collections import Counter
        c = Counter(x["mission"] for x in sem.CASES)
        for m in ("038", "039", "040", "041"): self.assertGreaterEqual(c[m], 3, m)
    def test_taxon_scopes(self):
        scopes = {s["crop"]: s["taxon"] for s in sem.taxon_scopes(self.index)}
        self.assertIn("juncea", scopes["indian-mustard"])
        self.assertIn("Echinochloa spp.", scopes["barnyard-millet"])  # genus-labelled
        self.assertNotEqual(scopes["little-millet"], scopes["proso-millet"])

class Test042Comparability(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.index = idx.build_index()
    def test_all_22_crosswalk_relations_recoverable(self):
        cw = comp.load_crosswalk()
        self.assertEqual(len(cw["relationships"]), 22)
        for r in cw["relationships"]:
            out = comp.compare(self.index, f"{r['a']['id']}:{r['a']['version']}", f"{r['b']['id']}:{r['b']['version']}")
            self.assertNotEqual(out["verdict"], "unknown", r)
            self.assertEqual(out["verdict"], comp.MAP[r["relation"]])
    def test_symmetric(self):
        a = comp.compare(self.index, "wheat:heading-gs55-variable:1", "wheat:anthesis-gs61-variable:1")
        b = comp.compare(self.index, "wheat:anthesis-gs61-variable:1", "wheat:heading-gs55-variable:1")
        self.assertEqual(a["verdict"], b["verdict"]); self.assertEqual(a["verdict"], "different_endpoint")
    def test_false_matches_rejected(self):
        cases = [("maize:anthesis-50-variable:1", "maize:silking-50-variable:1", "different_endpoint"),
                 ("cotton:half-plants-first-open-boll:1", "cotton:open-bolls-sampled-section:1", "different_endpoint"),
                 ("finger-millet:grain-iron-concentration:1", "finger-millet:mineral-bioaccessibility:1", "different_endpoint"),
                 ("pearl-millet:grain-yield-per-area:1", "finger-millet:grain-yield-five-plant-mean:1", "incompatible_scale")]
        for x, y, exp in cases:
            self.assertEqual(comp.compare(self.index, x, y)["verdict"], exp, (x, y))
    def test_unmatched_defaults_unknown_and_no_reviewed(self):
        # both continuous-scale variables with no crosswalk/profile relation -> default unknown
        out = comp.compare(self.index, "rice:variable-paddy-grain-length:1", "sesame:days-to-fifty-percent-flowering-2004-variable:1")
        self.assertEqual(out["verdict"], "unknown"); self.assertEqual(out["reviewed_equivalent_count"], 0)
    def test_forged_decision_rejected(self):
        a = idx.search(self.index, crop="rice", kind="variable")[0]; b = idx.search(self.index, crop="sesame", kind="variable")[0]
        out = comp.compare(self.index, f"{a['id']}:1", f"{b['id']}:1",
                           decisions=[{"a_id": a["id"], "a_version": 1, "b_id": b["id"], "b_version": 1}])
        self.assertNotEqual(out["verdict"], "reviewed_equivalent")

class Test043Catalogue(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.index = idx.build_index()
    def test_deterministic_and_candidate_only(self):
        a = json.dumps(cat.export_catalogue(self.index, crop="wheat"), sort_keys=True)
        b = json.dumps(cat.export_catalogue(self.index, crop="wheat"), sort_keys=True)
        self.assertEqual(a, b)
        p = cat.export_catalogue(self.index, crop="wheat")
        self.assertTrue(all(e["status"] == "candidate" for e in p["entries"]))
        self.assertTrue(all(e["formal_external_identifier"] is None for e in p["entries"]))
    def test_traversal_rejected(self):
        with self.assertRaises(ValueError): cat.export_catalogue(self.index, crop="../etc")
    def test_full_export_counts(self):
        p = cat.export_catalogue(self.index)
        self.assertEqual(p["counts"]["entries"], self.index["counts"]["records"])
        self.assertTrue(all(s["rights_state"] == "unverified" for e in p["entries"] for s in e["source_links"]))

if __name__ == "__main__":
    unittest.main(verbosity=2)
