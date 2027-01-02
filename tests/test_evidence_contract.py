"""Contract tests use synthetic values only; they are never scientific evidence."""

import sys
import unittest
from pathlib import Path

tools_path = Path(__file__).resolve().parents[1] / "garden-stage-gate" / "tools"
sys.path.insert(0, str(tools_path))
from evidence_contract import validate_receipt_contract

# These deliberately synthetic values test the contract, not a scientific result.
TEST_FIXTURE = {
    "source_revision": "a" * 40,
    "input_sha256": "b" * 64,
    "criterion_version": "test-v1",
    "evidence_receipt_ref": "fixture://synthetic/receipt-1",
    "_test_fixture": True,
}


class EvidenceReceiptContractTests(unittest.TestCase):
    def test_test_fixture_is_contract_valid_only_in_test_context(self):
        validate_receipt_contract(TEST_FIXTURE, purpose="test")
        with self.assertRaisesRegex(ValueError, "not scientific evidence"):
            validate_receipt_contract(TEST_FIXTURE)

    def test_accepts_full_sha256_git_revision(self):
        receipt = dict(TEST_FIXTURE, source_revision="c" * 64)
        validate_receipt_contract(receipt, purpose="test")

    def test_requires_all_four_provenance_fields(self):
        receipt = dict(TEST_FIXTURE)
        del receipt["criterion_version"]
        with self.assertRaisesRegex(ValueError, "criterion_version"):
            validate_receipt_contract(receipt, purpose="test")

    def test_source_revision_must_be_a_full_commit_sha(self):
        receipt = dict(TEST_FIXTURE, source_revision="a" * 12)
        with self.assertRaisesRegex(ValueError, "full lowercase Git commit SHA"):
            validate_receipt_contract(receipt, purpose="test")

    def test_input_hash_must_be_sha256(self):
        receipt = dict(TEST_FIXTURE, input_sha256="b" * 63)
        with self.assertRaisesRegex(ValueError, "64 lowercase hexadecimal"):
            validate_receipt_contract(receipt, purpose="test")

    def test_criterion_version_must_not_be_mutable_alias(self):
        receipt = dict(TEST_FIXTURE, criterion_version="latest")
        with self.assertRaisesRegex(ValueError, "fixed"):
            validate_receipt_contract(receipt, purpose="test")

    def test_scientific_receipt_cannot_use_local_or_test_only_references(self):
        for reference in (
            "C:\\temp\\receipt.json",
            "/tmp/receipt.json",
            "file:///tmp/receipt.json",
            "fixture://synthetic/receipt-1",
            "mock://synthetic/receipt-1",
        ):
            with self.subTest(reference=reference):
                receipt = dict(
                    TEST_FIXTURE, _test_fixture=False, evidence_receipt_ref=reference
                )
                with self.assertRaisesRegex(ValueError, "stable receipt reference"):
                    validate_receipt_contract(receipt)


if __name__ == "__main__":
    unittest.main()
