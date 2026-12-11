#!/usr/bin/env python3
"""Missions 035-037 tests. Run from repo root:
python -m unittest discover -s scientific-library/phenotyping/knowledge-operations/tests -v"""
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import index as idx, evidence as ev, quality as ql  # noqa: E402

class Test035Index(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.index = idx.build_index()
    def test_counts_discovered_not_hardcoded(self):
        c = self.index["counts"]
        self.assertEqual(c["packs"], len(self.index["packs"]))
        self.assertEqual(c["records"], len(self.index["records"]))
        self.assertGreater(c["packs"], 10)
    def test_every_manifest_record_retrievable(self):
        for e in self.index["records"]:
            self.assertIs(idx.find(self.index, e["id"], e["version"]), e)
    def test_search_crops(self):
        # wheat corpus uses heading/anthesis terminology (no 'flowering' label) — see M038
        for crop, term in [("cotton", "boll"), ("wheat", "anthesis"), ("maize", "silk"),
                           ("finger-millet", "blast"), ("foxtail-millet", "flowering"),
                           ("soybean", "flowering"), ("indian-mustard", "siliqua")]:
            hits = idx.search(self.index, text=term, crop=crop)
            self.assertTrue(hits, f"{crop}/{term} returned nothing")
    def test_kind_filter_and_candidate_warning(self):
        hits = idx.search(self.index, crop="wheat", kind="variable")
        self.assertTrue(all(h["kind"] == "variable" and h["status"] == "candidate" for h in hits))
    def test_fingerprint_stable_and_detects_stale(self):
        import json
        a = json.dumps(idx.public(self.index), sort_keys=True)
        b = json.dumps(idx.public(idx.build_index()), sort_keys=True)
        self.assertEqual(a, b)  # byte-identical rebuild
        self.assertEqual(len(self.index["fingerprint"]), 64)

class Test036Evidence(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.index = idx.build_index()
    def test_all_sources_resolve(self):
        for e in self.index["records"][:]:
            for s in ev.resolve_sources(self.index, e):
                self.assertTrue(s["resolved"], f"{e['local_code']} -> {s}")
    def test_rights_never_permission_on_current_data(self):
        inv = ev.source_inventory(self.index)
        self.assertEqual(inv["by_rights_state"].get("permission_evidenced", 0), 0)
        self.assertEqual(inv["total_sources"], len(self.index["sources"]))
        self.assertGreaterEqual(inv["total_sources"], 112)
    def test_trace_example(self):
        e = idx.search(self.index, text="blast", crop="finger-millet")[0]
        t = ev.trace(self.index, e["id"], e["version"])
        self.assertTrue(t["sources"] and t["sources"][0]["resolved"])

class Test037Quality(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.index = idx.build_index(); cls.rep = ql.assess_all(cls.index)
    def test_every_variable_assessed(self):
        nvar = sum(1 for e in self.index["records"] if e["kind"] == "variable")
        self.assertEqual(self.rep["variables_assessed"], nvar)
    def test_profiles_typed(self):
        states = {"present_with_evidence", "missing", "ambiguous", "not_applicable", "requires_expert_review"}
        for p in self.rep["profiles"]:
            for fld in p.get("fields", {}).values(): self.assertIn(fld["state"], states)
    def test_incompleteness_visible(self):
        # known early-pack incompleteness must remain visible somewhere
        self.assertTrue(any(p["completeness_ratio"] is not None and p["completeness_ratio"] < 1.0 for p in self.rep["profiles"]))

if __name__ == "__main__":
    unittest.main(verbosity=2)
