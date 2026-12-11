"""Offline regression tests for research-only Planteome ontology release locks."""
import hashlib
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from verify_release_locks import (
    ALLOWED, LockError, MANIFEST_VERSION, fetch_missing, metadata_from_obo,
    pinned_url, validate_manifest, verify, verify_bytes,
)


class PinnedOntologyTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.manifest = self.root / "release-locks.json"
        self.artifacts = self.root / "artifacts"
        self.items = []
        self.files = {}
        for code, (id_value, filename) in ALLOWED.items():
            content = (f"format-version: 1.2\n"
                       "data-version: releases/2026-01-01\n"
                       f"ontology: {id_value}\n\n"
                       "[Term]\n"
                       f"id: {code}:1234\n"
                       "name: primary term\n"
                       "is_obsolete: true\n\n"
                       "[Term]\n"
                       "id: BFO:9876\n"
                       "name: imported term\n\n").encode("utf-8")
            self.files[code] = content
            self.items.append({
                "ontology": code,
                "ontology_id": id_value,
                "filename": filename,
                "repository": f"Planteome/{id_value}-ontology",
                "tag": "v2026-01-01",
                "data_version": "releases/2026-01-01",
                "commit_sha1": "a" * 40,
                "git_blob_sha1": self.git_sha(content),
                "sha256": hashlib.sha256(content).hexdigest(),
                "size_bytes": len(content),
                "status": "reference_source_not_approved"
            })
        self.write_manifest()

    def tearDown(self):
        self.temp.cleanup()

    def write_manifest(self):
        self.manifest.write_text(json.dumps({"schema": MANIFEST_VERSION,
                                             "sources": self.items}), encoding="utf-8")

    @staticmethod
    def git_sha(content: bytes) -> str:
        return hashlib.sha1(b"blob " + str(len(content)).encode() + b"\0" + content).hexdigest()

    def write_artifacts(self):
        for item in self.items:
            target = self.artifacts / item["ontology"] / item["filename"]
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(self.files[item["ontology"]])

    def test_manifest_only_never_downloads(self):
        with patch("urllib.request.urlopen", side_effect=AssertionError("network called")):
            report = verify(self.manifest, None)
        self.assertEqual(len(report["sources"]), 4)
        self.assertEqual({x["status"] for x in report["sources"]},
                         {"manifest_valid_not_download_verified"})

    def test_pinned_commit_not_mutable_tag_used_in_url(self):
        self.assertIn("/" + "a" * 40 + "/", pinned_url(self.items[0]))
        self.assertNotIn("v2026-01-01/", pinned_url(self.items[0]))

    def test_byte_integrity_and_native_imported_and_obsolete_counts(self):
        self.write_artifacts()
        report = verify(self.manifest, self.artifacts)
        self.assertEqual(len(report["sources"]), 4)
        for item in report["sources"]:
            self.assertEqual(item["ontology_native_terms"], 1)
            self.assertEqual(item["ontology_native_obsolete_terms"], 1)
            self.assertEqual(item["imported_term_stanzas"], 1)
            self.assertEqual(item["status"], "verified_bytes_candidate_source")

    def test_tamper_detection(self):
        self.write_artifacts()
        target = self.artifacts / "PO" / "po.obo"
        target.write_bytes(target.read_bytes() + b"attacker")
        with self.assertRaisesRegex(LockError, "size mismatch"):
            verify(self.manifest, self.artifacts)

    def test_equal_length_mutation_detected_by_blob(self):
        self.write_artifacts()
        target = self.artifacts / "PO" / "po.obo"
        target.write_bytes(target.read_bytes().replace(b"primary", b"ordinal"))
        with self.assertRaisesRegex(LockError, "Git blob integrity mismatch"):
            verify(self.manifest, self.artifacts)

    def test_strong_hash_mismatch(self):
        self.items[0]["sha256"] = "b" * 64
        with self.assertRaisesRegex(LockError, "SHA-256 integrity mismatch"):
            verify_bytes(self.items[0], self.files["PO"])

    def test_manifest_rejects_duplicate_source(self):
        self.items[1] = self.items[0].copy()
        with self.assertRaisesRegex(LockError, "duplicate ontology"):
            validate_manifest({"schema": MANIFEST_VERSION, "sources": self.items})

    def test_manifest_rejects_pretend_publication(self):
        self.items[0]["status"] = "approved"
        with self.assertRaisesRegex(LockError, "approval boundary"):
            validate_manifest({"schema": MANIFEST_VERSION, "sources": self.items})

    def test_manifest_rejects_moving_tag_or_revision(self):
        self.items[0]["commit_sha1"] = "main"
        with self.assertRaisesRegex(LockError, "commit_sha1"):
            validate_manifest({"schema": MANIFEST_VERSION, "sources": self.items})

    def test_manifest_rejects_repository_url_injection(self):
        self.items[0]["repository"] = "https://evil.example/wrong"
        with self.assertRaisesRegex(LockError, "invalid repository"):
            validate_manifest({"schema": MANIFEST_VERSION, "sources": self.items})

    def test_ontology_data_version_mismatch(self):
        altered = self.files["PO"].replace(b"releases/2026-01-01", b"releases/2024-01-01")
        with self.assertRaisesRegex(LockError, "embedded ontology release"):
            metadata_from_obo(altered, "po", "releases/2026-01-01")

    def test_ontology_duplicate_ids_rejected(self):
        altered = self.files["PO"] + b"\n[Term]\nid: PO:1234\nname: duplicate\n"
        with self.assertRaisesRegex(LockError, "duplicate term ID"):
            metadata_from_obo(altered, "po", "releases/2026-01-01")

    def test_existing_artifact_not_overwritten_by_fetch(self):
        self.write_artifacts()
        target = self.artifacts / "PO" / "po.obo"
        with patch("urllib.request.urlopen", side_effect=AssertionError("should not fetch")):
            fetch_missing(self.items[0], target)
        self.assertEqual(target.read_bytes(), self.files["PO"])

    def test_missing_artifact_fails_offline(self):
        with self.assertRaisesRegex(LockError, "missing or unsafe"):
            verify(self.manifest, self.artifacts)


if __name__ == "__main__":
    unittest.main()
