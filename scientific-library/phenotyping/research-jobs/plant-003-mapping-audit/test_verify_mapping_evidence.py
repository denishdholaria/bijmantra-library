import hashlib
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from verify_mapping_evidence import EvidenceError, validate_source, verify_artifact, verify_bytes


class MappingSourceIntegrityTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.evidence_path = self.root / "evidence.json"
        self.artifact_path = self.root / "groundnut.obo"
        self.content = (
            "format-version: 1.2\n"
            "default-namespace: CO_337_groundnut\n"
            "ontology: co_337\n\n"
            "[Term]\n"
            "id: CO_337:0000001\n"
            "name: groundnut emergence time trait\n"
        ).encode("utf-8")
        self.source = {
            "repository": "Planteome/trait-mappings",
            "release_tag": "v1-14-26",
            "commit_sha1": "7de27e22a59f855d37c8e03eed4e08b5f12d346d",
            "artifact": "groundnut-trait-ontology_withcropname.obo",
            "raw_url": (
                "https://raw.githubusercontent.com/Planteome/trait-mappings/"
                "7de27e22a59f855d37c8e03eed4e08b5f12d346d/"
                "groundnut-trait-ontology_withcropname.obo"
            ),
            "size_bytes": len(self.content),
            "git_blob_sha1": self.git_blob_sha1(self.content),
            "sha256": hashlib.sha256(self.content).hexdigest(),
            "ontology_id": "co_337",
            "format_version": "1.2",
        }
        self.write_evidence()

    def tearDown(self):
        self.temp.cleanup()

    @staticmethod
    def git_blob_sha1(content: bytes) -> str:
        header = b"blob " + str(len(content)).encode("ascii") + b"\0"
        return hashlib.sha1(header + content).hexdigest()

    def write_evidence(self):
        self.evidence_path.write_text(
            json.dumps({
                "schema": "bijmantra.plant003.mapping_evidence.v1",
                "mission": "PLANT-003",
                "status": "research_only_not_approved",
                "source": self.source,
                "policy": {
                    "exact_equivalences_approved": 0,
                    "source_rights_reviewed": False,
                    "scientific_reviewed": False,
                    "imported_ontology_content": False,
                    "production_authority": False,
                },
            }),
            encoding="utf-8",
        )

    def test_pinned_source_lock_is_valid(self):
        self.assertEqual(validate_source(json.loads(self.evidence_path.read_text()) )["commit_sha1"],
                         self.source["commit_sha1"])

    def test_verified_bytes_report_candidate_status_without_approval(self):
        result = verify_bytes(self.source, self.content)
        self.assertEqual(result["status"], "verified_bytes_candidate_source")
        self.assertEqual(result["sha256"], self.source["sha256"])
        self.assertIs(result["scientific_equivalence_approved"], False)
        self.assertIs(result["rights_approved"], False)

    def test_equal_length_mutation_is_rejected(self):
        altered = self.content.replace(b"emergence", b"flowering")
        self.assertEqual(len(altered), len(self.content))
        with self.assertRaisesRegex(EvidenceError, "Git blob SHA-1 mismatch"):
            verify_bytes(self.source, altered)

    def test_header_identity_mismatch_is_rejected(self):
        altered = self.content.replace(b"ontology: co_337", b"ontology: co_338")
        source = dict(self.source)
        source["size_bytes"] = len(altered)
        source["git_blob_sha1"] = self.git_blob_sha1(altered)
        source["sha256"] = hashlib.sha256(altered).hexdigest()
        with self.assertRaisesRegex(EvidenceError, "OBO ontology ID mismatch"):
            verify_bytes(source, altered)

    def test_unpinned_url_is_rejected(self):
        evidence = json.loads(self.evidence_path.read_text())
        evidence["source"]["raw_url"] = "https://raw.githubusercontent.com/Planteome/trait-mappings/main/file.obo"
        with self.assertRaisesRegex(EvidenceError, "raw URL"):
            validate_source(evidence)

    def test_local_verification_does_not_use_network(self):
        self.artifact_path.write_bytes(self.content)
        with patch("urllib.request.urlopen", side_effect=AssertionError("network called")):
            result = verify_artifact(self.evidence_path, self.artifact_path)
        self.assertEqual(result["sha256"], self.source["sha256"])

    def test_fetch_uses_pinned_artifact_and_verifies_before_write(self):
        response = unittest.mock.MagicMock()
        response.__enter__.return_value.read.return_value = self.content
        with patch("urllib.request.urlopen", return_value=response) as urlopen:
            result = verify_artifact(self.evidence_path, self.artifact_path, fetch=True)
        urlopen.assert_called_once()
        self.assertIn(self.source["commit_sha1"], urlopen.call_args.args[0].full_url)
        self.assertEqual(self.artifact_path.read_bytes(), self.content)
        self.assertEqual(result["sha256"], self.source["sha256"])

    def test_fetch_does_not_save_unverified_bytes(self):
        response = unittest.mock.MagicMock()
        response.__enter__.return_value.read.return_value = self.content + b"tampered"
        with patch("urllib.request.urlopen", return_value=response):
            with self.assertRaisesRegex(EvidenceError, "source size mismatch"):
                verify_artifact(self.evidence_path, self.artifact_path, fetch=True)
        self.assertFalse(self.artifact_path.exists())

    def test_approved_status_cannot_be_asserted_by_byte_verifier(self):
        evidence = json.loads(self.evidence_path.read_text())
        evidence["policy"]["scientific_reviewed"] = True
        with self.assertRaisesRegex(EvidenceError, "cannot promote"):
            validate_source(evidence)


if __name__ == "__main__":
    unittest.main()
