#!/usr/bin/env python3
"""Adversarial independent crop-pack regression tests (no external downloads)."""
import copy
import json
import shutil
import tempfile
import unittest
from pathlib import Path

from crop_packs import PackError, validate_repository, write_pack_locks

SOURCE = Path(__file__).resolve().parents[1]


class IndependentPacks(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.pheno = Path(self.temp.name) / "phenotyping"
        shutil.copytree(SOURCE / "schemas", self.pheno / "schemas")
        self.cotton = self.pheno / "crops" / "cotton" / "0.1.0"
        self.rice = self.pheno / "crops" / "rice" / "0.1.0"
        shutil.copytree(SOURCE / "examples" / "cotton", self.cotton)
        shutil.copytree(SOURCE / "examples" / "rice", self.rice)
        # Mission 001 kept the cotton workflow outside its manifest. Candidate
        # packs must explicitly enumerate every JSON asset; register it here.
        manifest_file = self.cotton / "manifest.json"
        manifest = json.loads(manifest_file.read_text())
        manifest["workflow_files"] = ["workflow.json"]
        manifest_file.write_text(json.dumps(manifest, indent=2))
        # Both independent agent outputs deliberately contain original synthetic
        # candidate records; this tests the transport/validator, not crop science.
        for pack in (self.cotton, self.rice):
            write_pack_locks(pack)

    def mutate(self, folder, filename, change, relock=False):
        path = folder / filename
        data = json.loads(path.read_text())
        change(data)
        path.write_text(json.dumps(data, indent=2) + "\n")
        if relock:
            (folder / "record-locks.sha256.json").unlink()
            write_pack_locks(folder)

    def reject(self):
        with self.assertRaises(PackError):
            validate_repository(self.pheno)

    def test_valid_independent_packs(self):
        self.assertEqual(validate_repository(self.pheno), 2)

    def test_invalid_record_schema(self):
        self.mutate(self.cotton, "records/01-opened-boll-count.json",
                    lambda d: d.pop("definition"), True)
        self.reject()

    def test_missing_trait_reference(self):
        self.mutate(self.cotton, "records/08-opened-count-variable.json",
                    lambda d: d["details"]["trait_ref"].update(id="00000000-0000-4000-8000-000000000001"), True)
        self.reject()

    def test_wrong_semantic_reference_kind(self):
        self.mutate(self.cotton, "records/08-opened-count-variable.json",
                    lambda d: d["details"].update(method_ref=d["details"]["scale_ref"]), True)
        self.reject()

    def test_duplicate_record_identity(self):
        self.mutate(self.rice, "records/01-leaf-blast-severity.json",
                    lambda d: d.update(id="10000000-0000-4000-8000-000000000001"), True)
        self.reject()

    def test_missing_source_attribution(self):
        self.mutate(self.cotton, "records/01-opened-boll-count.json",
                    lambda d: d.update(source_ids=["00000000-0000-4000-8000-000000000001"]), True)
        self.reject()

    def test_invalid_source_rights(self):
        self.mutate(self.rice, "irri-reference.json",
                    lambda d: d.update(redistribution_allowed=True))
        self.reject()

    def test_source_release_mismatch(self):
        def external(d):
            d.update(origin="external", evidence_class="unverified",
                     external_origin={"publisher": "Cotton Institute", "original_identifier": "T1",
                                      "release": "v3"})
        self.mutate(self.cotton, "records/01-opened-boll-count.json", external, True)
        self.reject()

    def test_missing_dependency(self):
        self.mutate(self.cotton, "manifest.json",
                    lambda d: d["dependencies"].append(
                        {"pack_id": "bm-absent", "version": "1.0.0",
                         "digest_sha256": "0" * 64}))
        self.reject()

    def test_unsupported_approval(self):
        self.mutate(self.cotton, "manifest.json", lambda d: d.update(status="published",
                    approval={"scientific":"Agent", "licence":"Agent",
                              "publisher":"Agent", "approved_date":"2026-12-10"}))
        self.reject()

    def test_unsupported_record_approval(self):
        self.mutate(self.cotton, "records/01-opened-boll-count.json",
                    lambda d: d.update(status="approved"), True)
        self.reject()

    def test_synthetic_impersonation(self):
        self.mutate(self.cotton, "records/01-opened-boll-count.json",
                    lambda d: d.update(origin="external",
                         external_origin={"publisher":"IRRI", "original_identifier":"official", "release":"1"}), True)
        self.reject()

    def test_changed_locked_definition(self):
        self.mutate(self.cotton, "records/01-opened-boll-count.json",
                    lambda d: d.update(definition="Silently altered historical scientific definition"))
        self.reject()

    def test_invalid_version_edge(self):
        self.mutate(self.cotton, "records/01-opened-boll-count.json",
                    lambda d: d.update(predecessor={"id":d["id"],"version":2}), True)
        self.reject()

    def test_unsafe_path(self):
        self.mutate(self.cotton, "manifest.json",
                    lambda d: d["source_files"].append("../../rice/0.1.0/source.json"))
        self.reject()

    def test_orphan_crop_directory(self):
        orphan = self.pheno / "crops" / "maize" / "0.1.0"
        orphan.mkdir(parents=True)
        (orphan / "report.json").write_text("{}")
        self.reject()

    def test_empty_or_partial_report(self):
        self.mutate(self.rice, "report.json", lambda d: d.update(coverage_domains=[]))
        self.reject()

    def test_invalid_formula_symbols(self):
        self.mutate(self.cotton, "records/13-boll-opening-ratio.json",
                    lambda d: d["details"].update(formula="100 * opened / imaginary"), True)
        self.reject()

    def test_invalid_formula_execution(self):
        self.mutate(self.cotton, "records/13-boll-opening-ratio.json",
                    lambda d: d["details"].update(formula="__import__('os').system('echo bad')"), True)
        self.reject()

    def test_scale_bounds(self):
        self.mutate(self.cotton, "records/07-percentage-0-100.json",
                    lambda d: d["details"]["value_domain"].update(minimum=200), True)
        self.reject()

    def test_workflow_bad_reference(self):
        self.mutate(self.cotton, "manifest.json",
                    lambda d: d.update(workflow_files=["workflow.json"]))
        self.mutate(self.cotton, "workflow.json",
                    lambda d: d["variables"][0].update(version=999))
        self.reject()

    def test_dependency_access_pinned(self):
        from crop_packs import digest
        self.mutate(self.cotton, "manifest.json", lambda d: d["dependencies"].append(
            {"pack_id":"bm-rice-architecture-fixture", "version":"0.1.0",
             "digest_sha256":digest(self.rice / "manifest.json")}))
        self.assertEqual(validate_repository(self.pheno), 2)
        self.mutate(self.rice, "manifest.json", lambda d: d.update(crop="Changed"))
        self.reject()



    def test_unlisted_json_is_not_ignored(self):
        (self.cotton / "records" / "stray.json").write_text("{broken")
        self.reject()

    def test_concept_id_kind_collision_across_versions(self):
        self.mutate(self.cotton, "records/02-eligible-boll-count.json",
                    lambda d: d.update(id="10000000-0000-4000-8000-000000000001", version=2), True)
        self.reject()

    def test_alias_reassignment_to_distinct_id(self):
        self.mutate(self.rice, "records/01-leaf-blast-severity.json",
                    lambda d: d.update(namespace="bm-cotton-synthetic",
                                       local_code="opened-boll-count"), True)
        self.reject()

    def test_conflicting_source_identifier_between_packs(self):
        self.mutate(self.rice, "source.json",
                    lambda d: d.update(id="10000000-0000-4000-8000-000000000090"))
        self.reject()

    def test_record_lock_regeneration_not_silent(self):
        with self.assertRaises(PackError):
            write_pack_locks(self.cotton)

    def test_unverified_exact_mapping_cannot_claim_review(self):
        self.mutate(self.cotton, "records/14-count-bounds.json",
                    lambda d: d.update(kind="mapping",
                        details={"source_ref":{"id":"10000000-0000-4000-8000-000000000001","version":1},
                                 "target_ref":{"id":"10000000-0000-4000-8000-000000000002","version":1},
                                 "relation":"exact", "rationale":"An unreviewed equivalence assertion",
                                 "review_state":"reviewed", "verified_by":"Agent"}), True)
        self.reject()


    def make_new_agent_pack(self):
        """Build a THIRD crop from scratch rather than copying Mission 001 examples."""
        folder = self.pheno / "crops" / "maize" / "0.1.0"
        (folder / "records").mkdir(parents=True)
        source_id = "30000000-0000-4000-8000-000000000090"
        source = {"id":source_id, "title":"Independent synthetic maize test",
                  "publisher":"Local validation fixture", "source_type":"synthetic",
                  "accessed_date":"2026-12-10", "evidence_locator":"Newly constructed agent B candidate fixture",
                  "licence_status":"not_applicable", "redistribution_allowed":False}
        (folder / "source.json").write_text(json.dumps(source))
        details = [
            ("trait", {"trait_domains":["growth"], "research_purposes":["demonstration"]}),
            ("method", {"procedure":"Measure synthetic stem length in fixed maize plants.",
                        "sampling_unit":"plant"}),
            ("scale", {"scale_type":"continuous", "value_domain":
                       {"description":"Synthetic length in centimetres","minimum":0,"maximum":250},
                       "unit":"cm"}),
            ("variable", {
                "trait_ref":{"id":"30000000-0000-4000-8000-000000000001","version":1},
                "method_ref":{"id":"30000000-0000-4000-8000-000000000002","version":1},
                "scale_ref":{"id":"30000000-0000-4000-8000-000000000003","version":1}
            })
        ]
        record_files = []
        for i,(kind, detail) in enumerate(details, start=1):
            record = {"schema_version":"0.1.0",
                      "id":f"30000000-0000-4000-8000-{i:012d}",
                      "version":1, "kind":kind,"namespace":"bm-maize-independent",
                      "local_code":f"maize-{kind}", "label":f"Synthetic maize {kind}",
                      "definition":"Independent maize engineering-only test for the common candidate contract.",
                      "status":"candidate", "origin":"bijmantra", "evidence_class":"synthetic",
                      "source_ids":[source_id],
                      "provenance":{"created_by_type":"agent","created_by":"Independent test agent",
                                    "accessed_date":"2026-12-10",
                                    "evidence_locator":"Independent synthetic crop generation test"},
                      "scope":{"taxon":"Zea mays L."}, "details":detail}
            name=f"records/{i:02d}-{kind}.json"
            (folder / name).write_text(json.dumps(record))
            record_files.append(name)
        manifest={"schema_version":"0.1.0","pack_id":"bm-maize-independent-test",
                  "version":"0.1.0","crop":"Maize","taxon_scientific_name":"Zea mays L.",
                  "status":"candidate","generated_at":"2026-12-10",
                  "research_agent":"Independent test agent","record_files":record_files,
                  "source_files":["source.json"],"dependencies":[],"report_file":"report.json"}
        report={"mission_id":"001B-maize-independent","crop":"Maize","status":"candidate",
                "sources_checked":0,"records_candidate":4,"coverage_domains":["growth"],
                "unresolved":["No scientific validation attempted"],
                "licence_blocks":[],"method_conflicts":[],
                "validation":{"schema_passed":True,"semantic_passed":True,
                              "notes":"Structural fixture only"}}
        (folder / "manifest.json").write_text(json.dumps(manifest))
        (folder / "report.json").write_text(json.dumps(report))
        (folder / "README.md").write_text("# New independent synthetic candidate pack\n")
        write_pack_locks(folder)
        return folder

    def test_fresh_agent_pack_not_derived_from_examples(self):
        self.make_new_agent_pack()
        self.assertEqual(validate_repository(self.pheno), 3)

    def test_fresh_agent_pack_mutation_rejected(self):
        folder=self.make_new_agent_pack()
        self.mutate(folder, "records/04-variable.json",
                    lambda d:d["details"]["scale_ref"].update(version=9), True)
        self.reject()

if __name__ == "__main__":
    unittest.main()
