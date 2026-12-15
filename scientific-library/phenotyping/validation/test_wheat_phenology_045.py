#!/usr/bin/env python3
"""Mission 045 focused tests: wheat phenology correction invariants.

Covers mission s.9 items 1-10 against the live pack + register. Negative
cases mutate copies in memory and require the semantic guard to reject them.
"""
from __future__ import annotations

import hashlib
import json
import subprocess
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
PHENO = HERE.parent
PACK = PHENO / "crops/wheat/0.1.0"
REPORT = PHENO / "reports/wheat-phenology-045"
BASE = "e10f45d48fc32f9d3f7d4f99fb5ded457aa3be81"
V1_15 = [f"{i:03d}-" for i in range(1, 16)]
sys.path.insert(0, str(PHENO / "knowledge-operations"))
sys.path.insert(0, str(REPORT))


def load(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def git_show(rel):
    r = subprocess.run(["git", "show", f"{BASE}:{rel}"], cwd=PHENO.parents[1],
                       capture_output=True)
    if r.returncode != 0:
        raise unittest.SkipTest(f"base commit unavailable: {r.stderr.decode()[:200]}")
    return r.stdout


def pack_records():
    man = load(PACK / "manifest.json")
    return man, {rel: load(PACK / rel) for rel in man["record_files"]}


def semantics_ok(rec):
    """Guard: a plot-event record must keep individual-stage and plot-rule distinct."""
    txt = rec["definition"]
    sem = (rec.get("details") or {}).get("semantics_mission045") or {}
    return ("50%" in txt and "plot" in txt.lower()
            and sem.get("observation_level", "").startswith("plot_assigned")
            and bool(sem.get("distinct_from")))


class TestMission045(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.man, cls.recs = pack_records()
        cls.register = load(REPORT / "SCIENTIFIC-CORRECTION-REGISTER.json")
        cls.locks = load(PACK / "record-locks.sha256.json")["files"]

    # 1+2: originals byte-identical, original lock entries unchanged
    def test_original_records_byte_identical_to_base(self):
        # Enumerate BASE lock entries (additive expansions after BASE must not
        # turn this check into a skip — PACK-EXPAND-008 fix, 2026-12-15).
        base_locks = json.loads(git_show(
            "scientific-library/phenotyping/crops/wheat/0.1.0/record-locks.sha256.json"))["files"]
        for rel in sorted(base_locks):
            if "-v2" in rel:
                continue
            base_bytes = git_show(f"scientific-library/phenotyping/crops/wheat/0.1.0/{rel}")
            self.assertEqual((PACK / rel).read_bytes(), base_bytes, rel)

    def test_original_lock_entries_unchanged(self):
        base_locks = json.loads(git_show(
            "scientific-library/phenotyping/crops/wheat/0.1.0/record-locks.sha256.json"))["files"]
        self.assertEqual(len(base_locks), 30)
        for rel, h in base_locks.items():
            self.assertEqual(self.locks[rel], h, rel)

    # 3: every correction references a real source record
    def test_register_references_real_records_and_sources(self):
        source_ids = {load(PACK / rel)["id"] for rel in self.man["source_files"]}
        by_idfile = {}
        for rel, rec in self.recs.items():
            by_idfile[(rec["id"], rec["version"])] = rec
            self.assertTrue(set(rec["source_ids"]).issubset(source_ids), rel)
        for row in self.register["dispositions"]:
            self.assertIn((row["id"], row["version"]), by_idfile, row["record_file"])

    # 4: proposed version identities do not collide
    def test_v2_identities_unique_and_predecessor_linked(self):
        keys = [(r["namespace"], r["local_code"], r["version"]) for r in self.recs.values()]
        self.assertEqual(len(keys), len(set(keys)))
        for rel, rec in self.recs.items():
            if rec["version"] == 2:
                self.assertEqual(rec["predecessor"], {"id": rec["id"], "version": 1}, rel)
                self.assertIn((rec["id"], 1), {(r["id"], r["version"]) for r in self.recs.values()})

    # 5+6: revision cannot silently redefine / levels stay distinct (incl. negative)
    def test_v2_separates_individual_stage_from_plot_threshold(self):
        for rel, rec in sorted(self.recs.items()):
            if rec["version"] != 2:
                continue
            v1 = self.recs["records/" + rel.split("/")[-1].replace("-v2.json", ".json")]
            self.assertEqual(rec["kind"], v1["kind"], rel)
            self.assertEqual(rec["label"], v1["label"], rel)  # same concept identity
            self.assertEqual(rec["scope"]["taxon"], v1["scope"]["taxon"], rel)
            if rec["kind"] in ("trait", "variable"):
                self.assertTrue(semantics_ok(rec), rel)
        # negative: conflating GS59 into the GS55 trait must be rejected by the guard
        bad = json.loads(json.dumps(self.recs["records/001-trait-heading-gs55-v2.json"]))
        bad["definition"] = "Wheat GS59 full heading date, individual shoot stage."
        bad["details"].pop("semantics_mission045", None)
        self.assertFalse(semantics_ok(bad))

    def test_v2_refs_point_to_v2(self):
        for rel, rec in self.recs.items():
            if rec["version"] != 2:
                continue
            d = rec["details"]
            refs = []
            if rec["kind"] == "variable":
                refs = [d["trait_ref"], d["method_ref"], d["scale_ref"]]
            elif rec["kind"] == "protocol":
                refs = [d["variable_ref"]]
            for ref in refs:
                self.assertEqual(ref["version"], 2, f"{rel} -> {ref}")

    # 7: heading and anthesis never equivalent (engine + register)
    def test_heading_anthesis_never_equivalent(self):
        import comparability as kcomp
        import index as kidx
        idx = kidx.build_index()
        for a, b in [("wheat:heading-gs55-trait:1", "wheat:anthesis-gs61-trait:1"),
                     ("wheat:heading-gs55-variable:1", "wheat:anthesis-gs61-variable:1"),
                     ("wheat:heading-gs55-trait:2", "wheat:anthesis-gs61-trait:2"),
                     ("wheat:heading-gs55-variable:2", "wheat:anthesis-gs61-variable:2"),
                     ("wheat:anthesis-gs61-trait:1", "maize:anthesis-50-trait:1")]:
            verdict = kcomp.compare(idx, a, b)["verdict"]
            self.assertNotEqual(verdict, "reviewed_equivalent", f"{a} vs {b}")
        manual = load(REPORT / "COMPARABILITY-DECISIONS.json")["manual_pairs_source_justified"]
        gs_pairs = [m for m in manual if "GS59" in m["comparison"] or "GS65" in m["comparison"]]
        self.assertTrue(gs_pairs and all(m["verdict"] == "different_endpoint" for m in gs_pairs))
        # no GS59/GS65 pack records may exist claiming these concepts
        for r in self.recs.values():
            self.assertNotIn("GS59", r["label"])
            self.assertNotIn("GS65", r["label"])

    # 8: missing evidence cannot be treated as verified
    def test_unresolved_cannot_be_verified(self):
        for row in self.register["dispositions"]:
            if row["evidence_classification"] not in ("verified_original", "verified_secondary"):
                self.assertNotIn("proposed_version", row)
        for prop in self.register["new_concept_proposals_not_created"]:
            self.assertEqual(prop["disposition"], "requires_expert_review")
            self.assertNotIn("proposed_version", prop)
        comp = load(REPORT / "MEASUREMENT-COMPLETENESS.json")
        unknown_fields = [f for v in comp["variables"] for f in v["after_assessment"]["fields"].values()
                          if f["state"] in ("unresolved", "missing", "ambiguous", "requires_expert_review")]
        self.assertTrue(unknown_fields, "unknowns must remain visible")

    # 9: source-rights status cannot be upgraded
    def test_source_rights_not_upgraded(self):
        for rel in self.man["source_files"]:
            src = load(PACK / rel)
            self.assertEqual(src["licence_status"], "unverified", rel)
            self.assertFalse(src["redistribution_allowed"], rel)
            base_src = json.loads(git_show(f"scientific-library/phenotyping/crops/wheat/0.1.0/{rel}"))
            self.assertEqual(src, base_src, rel)

    # 10: generated reports reproducible from builder
    def test_reports_reproducible(self):
        import build_045
        self.assertEqual(build_045.register(), self.register)
        self.assertEqual(build_045.completeness(), load(REPORT / "MEASUREMENT-COMPLETENESS.json"))
        self.assertEqual(build_045.comparability(), load(REPORT / "COMPARABILITY-DECISIONS.json"))
        # builder v2 generation is deterministic and matches files on disk
        for fam_name, fam in build_045.FAMILIES.items():
            for name in fam["files"]:
                v1 = load(PACK / "records" / name)
                expect = build_045.make_v2(v1, fam)
                got = load(PACK / "records" / build_045.v2_filename(name))
                self.assertEqual(expect, got, f"{fam_name}/{name}")


if __name__ == "__main__":
    unittest.main()
