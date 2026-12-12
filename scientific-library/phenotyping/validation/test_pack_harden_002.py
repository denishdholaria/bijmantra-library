#!/usr/bin/env python3
"""PACK-HARDEN-002 regression tests: claim-evidence model, flag/protocol
registers, crosswalk semantics, review-packet integrity, negative controls.

Deterministic and offline: verifies committed registers against live packs
and Wave-4/Wave-3 historical layers. No network access.
"""
from __future__ import annotations

import csv
import json
import re
from pathlib import Path
import unittest

HERE = Path(__file__).resolve().parent
PHENO = HERE.parent
R2 = PHENO / "reports/pack-hardening-002"
W4 = PHENO / "reports/pack-hardening-wave4"
W3 = PHENO / "reports/multi-crop-ontology-quality-wave3"
NEW27 = ["cowpea", "lentil", "mungbean", "faba-bean", "bambara-groundnut", "common-bean",
         "barley", "oat", "sweetpotato", "potato", "yam", "cassava", "apple", "blueberry",
         "strawberry", "banana", "grape", "brachiaria", "sainfoin", "castor", "sunflower",
         "sugar-beet", "sugar-kelp", "quinoa", "red-clover", "coconut", "woody-plant"]


def load(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def live_v1_keys():
    keys = set()
    for pack in NEW27:
        man = load(PHENO / "crops" / pack / "0.1.0/manifest.json")
        for rel in man["record_files"]:
            r = load(PHENO / "crops" / pack / "0.1.0" / rel)
            if r["version"] == 1:
                keys.add((pack, r["id"], r["version"]))
    return keys


class ClaimEvidenceTests(unittest.TestCase):
    def test_ledger_432_and_levels_consistent(self):
        led = load(R2 / "CLAIM-EVIDENCE-LEDGER.json")
        self.assertEqual(led["records_audited"], 432)
        self.assertEqual(len(led["rows"]), 432)
        for r in led["rows"]:
            lv = r["evidence_levels"]
            self.assertEqual(len(lv), 10, r["local_code"])
            self.assertTrue(lv["1_source_registered"], r["local_code"])
            self.assertTrue(lv["10_independent_review_pending"], r["local_code"])
            self.assertFalse(r["independently_approved"], r["local_code"])
            self.assertFalse(r["redistribution_allowed"], r["local_code"])
            if lv["6_claim_supported"]:
                # support must never be claimed from registration/locator length alone
                self.assertTrue(lv["3_source_edition_verified"], r["local_code"])
                self.assertTrue(lv["4_original_publication_inspected"], r["local_code"])
                self.assertTrue(lv["5_relevant_section_located"], r["local_code"])
                self.assertGreaterEqual(r["claim_token_support_fraction"], 0.55)
                self.assertGreaterEqual(r["claim_window_token_support_fraction"], 0.40)
            self.assertEqual(r["claim_status"] == "evidence_unavailable",
                             lv["9_evidence_unavailable"], r["local_code"])

    def test_wave4_heuristic_preserved_not_reused(self):
        led = load(R2 / "CLAIM-EVIDENCE-LEDGER.json")
        w4 = {(x["pack"], x["record_id"]): x["evidence_classification"]
              for x in load(W4 / "RECORD-QUALITY-MATRIX.json")["rows"]}
        for r in led["rows"]:
            self.assertEqual(r["wave4_evidence_classification"],
                             w4[(r["pack"], r["record_id"])], r["local_code"])
        # cassava HI v1 must remain partially_supported (not silently upgraded)
        cass = {(r["record_id"]): r for r in led["rows"] if r["pack"] == "cassava"}
        self.assertEqual(cass["c3340001-0000-4000-8000-000000000009"]["claim_status"],
                         "partially_supported")

    def test_historical_v1_identifiers_unchanged(self):
        w4_ids = {(x["pack"], x["record_id"], x["version"])
                  for x in load(W4 / "RECORD-QUALITY-MATRIX.json")["rows"]}
        self.assertTrue(w4_ids.issubset(live_v1_keys()))


class FlagAndProtocolTests(unittest.TestCase):
    def test_98_flags_individually_dispositioned(self):
        reg = load(R2 / "FLAG-RESOLUTION-REGISTER.json")
        self.assertEqual(reg["flagged_records_investigated"], 98)
        keys = {(r["pack"], r["record_id"], r["version"]) for r in reg["rows"]}
        self.assertEqual(len(keys), 98)
        w4_flagged = {(x["pack"], x["record_id"], x["version"])
                      for x in load(W4 / "RECORD-QUALITY-MATRIX.json")["rows"] if x["flags"]}
        self.assertEqual(keys, w4_flagged)
        for r in reg["rows"]:
            self.assertTrue(r["original_flag"])
            self.assertTrue(r["scientific_finding"])
            self.assertTrue(r["independent_review_required"])

    def test_108_methods_all_classified(self):
        pr = load(R2 / "PROTOCOL-REPRODUCIBILITY.json")
        self.assertEqual(pr["methods_assessed"], 108)
        allowed = {"reproducible_from_verified_source_instructions",
                   "reproducible_when_explicitly_identified_study_parameters_are_supplied",
                   "partially_documented", "scientifically_ambiguous",
                   "contradicted_by_primary_evidence", "not_verifiable_from_accessible_evidence"}
        dims25 = {"biological_measurand", "taxonomic_applicability", "biological_entity_or_organ",
                  "experimental_unit", "sampling_unit", "sampling_strategy", "sample_size",
                  "growth_stage", "observation_timing", "timing_origin", "measurement_endpoint",
                  "instrument_or_visual_technique", "instrument_calibration", "scale_type",
                  "numerical_unit", "numerical_precision", "categorical_states",
                  "aggregation_method", "replication_requirements", "treatment_conditions",
                  "environmental_context", "missing_value_meaning", "source_prescribed_procedure",
                  "study_specific_parameters", "evidence_completeness"}
        for r in pr["rows"]:
            self.assertIn(r["classification"], allowed, r["local_code"])
            self.assertEqual(set(r["dimensions"].keys()), dims25, r["local_code"])


class CrosswalkTests(unittest.TestCase):
    def test_empty_crosswalk_is_not_a_pass(self):
        cw = load(R2 / "CROSSWALK-SEMANTIC-READINESS.json")
        self.assertEqual(cw["packs_audited"], 27)
        by_pack = {r["pack"]: r for r in cw["rows"]}
        apple = by_pack["apple"]
        self.assertTrue(apple["no_supported_candidates_found"])
        self.assertEqual(apple["identifiers_checked"], 0)
        self.assertTrue(apple["scientific_incompatibility_recorded"])
        self.assertTrue(apple["independent_review_pending"])
        sain = by_pack["sainfoin"]
        self.assertEqual(sain["identifiers_checked"], 4)
        self.assertEqual(sain["identifiers_valid"], 4)
        self.assertIn("CO_369:0000001", sain["co_ids_cited_in_crosswalk_doc"])


class ReviewPacketTests(unittest.TestCase):
    def test_nine_packets_consistent_and_unapproved(self):
        cons = load(R2 / "REVIEW-DISPOSITION-CONSISTENCY.json")
        self.assertEqual(cons["ready_packets"], 9)
        readiness = load(W3 / "REVIEW-READINESS.json")["rows"]
        ready_ids = {r["packet_id"] for r in readiness if r["readiness"] == "ready_for_reviewer"}
        self.assertEqual({r["packet_id"] for r in cons["rows"]}, ready_ids)
        for r in cons["rows"]:
            self.assertFalse(r["independently_approved"])
            self.assertTrue(r["reviewer_fields_empty"])
            self.assertTrue((R2 / "dossiers" / f"{r['packet_id']}.md").is_file())

    def test_reviewer_fields_empty_everywhere(self):
        with io_open() as fh:
            queue = list(csv.DictReader(fh))
        self.assertEqual(len(queue), 9)
        for row in queue:
            for f in ("decision", "decision_scope", "scientific_justification",
                      "reviewer_identity", "review_date", "evidence_confirmation"):
                self.assertEqual(row[f], "", (row["packet_id"], f))
        for f in (R2 / "dossiers").glob("*.md"):
            txt = f.read_text(encoding="utf-8")
            self.assertIn("Reviewer identity: ______", txt, f.name)
            self.assertNotRegex(txt, r"Reviewer identity: (?![_])\S", f.name)

    def test_cross_taxon_safeguard_preserved(self):
        readiness = load(W3 / "REVIEW-READINESS.json")["rows"]
        brassica = [r for r in readiness if r["packet_id"].startswith("brassica-co348")]
        self.assertEqual(len(brassica), 2)
        for r in brassica:
            self.assertEqual(r["verdict_proposal"], "taxonomic_mismatch")
            self.assertFalse(r["independently_approved"])


class EvidenceGapTests(unittest.TestCase):
    def test_five_gaps_documented(self):
        gaps = load(R2 / "EVIDENCE-GAP-CLOSURE.json")
        self.assertEqual(gaps["cases"], 5)
        by_id = {r["packet_id"]: r for r in gaps["rows"]}
        self.assertIn("explicitly_incompatible",
                      by_id["pearl-millet-co327__grain-yield-per-area__CO_327:0000229"]["updated_research_recommendation"])
        for r in gaps["rows"]:
            self.assertTrue(r["investigation"] and r["finding"] and r["unresolved"])


class SnapshotTests(unittest.TestCase):
    def test_additive_snapshots_created(self):
        for rel, nvars in [("cassava-co334/snapshot-master-3678b89", 584),
                           ("common-bean-co335/snapshot-master-e489b43", 167)]:
            man = load(PHENO / "external-sources" / rel / "manifest.json")
            self.assertEqual(man["index"]["variables"], nvars, rel)
            self.assertEqual(man["state"], "source_candidate_unapproved", rel)
            self.assertTrue((PHENO / "external-sources" / rel / "variables.tsv.gz").is_file())


class BatchMTests(unittest.TestCase):
    def test_barley_source_corrected(self):
        src = load(PHENO / "crops/barley/0.1.0/sources/01-source.json")
        self.assertEqual(src["url"], "https://hdl.handle.net/10568/73325")

    def test_cassava_hi_derivation_semantics(self):
        import ast
        man = load(PHENO / "crops/cassava/0.1.0/manifest.json")
        all_recs = [json.loads((PHENO / "crops/cassava/0.1.0" / rel).read_text(encoding="utf-8")) for rel in man["record_files"]]
        recs = {r["local_code"]: r for r in all_recs}
        der = recs["harvest-index-2010-derivation"]
        self.assertEqual(der["details"]["zero_policy"], "not-computable")
        self.assertEqual(der["details"]["missing_policy"], "not-computable")
        self.assertEqual(der["details"]["output_variable_ref"]["version"], 2)
        tree = ast.parse(der["details"]["formula"], mode="eval")
        def ev(env):
            return eval(compile(tree, "<formula>", "eval"), {"__builtins__": {}}, env)  # noqa: S307 - test-local AST from repo record
        self.assertAlmostEqual(ev({"root_wt": 6.0, "above_wt": 4.0}), 0.6)
        with self.assertRaises(ZeroDivisionError):
            ev({"root_wt": 0.0, "above_wt": 0.0})
        # v2 chain predecessors resolve to v1 with same identity
        for code in ("harvest-index-2010-trait", "harvest-index-2010-method",
                     "harvest-index-2010-scale", "harvest-index-2010-variable"):
            v2 = [r for r in all_recs if r["local_code"] == code and r["version"] == 2]
            self.assertEqual(len(v2), 1, code)
            self.assertEqual(v2[0]["predecessor"]["version"], 1, code)
        # v1 HI records still present and unchanged in identity
        v1 = [r for r in all_recs if r["local_code"] == "harvest-index-2010-method" and r["version"] == 1]
        self.assertEqual(len(v1), 1)

    def test_sainfoin_v2_methods(self):
        man = load(PHENO / "crops/sainfoin/0.1.0/manifest.json")
        codes = set()
        for rel in man["record_files"]:
            r = load(PHENO / "crops/sainfoin/0.1.0" / rel)
            if r["version"] == 2:
                codes.add(r["local_code"])
                self.assertIn("predecessor", r)
        self.assertEqual(codes, {"canopy-height-td-method", "leaflet-length-td-method"})


def io_open():
    return open(R2 / "SCIENTIST-REVIEW-QUEUE.csv", encoding="utf-8", newline="")


if __name__ == "__main__":
    unittest.main()
