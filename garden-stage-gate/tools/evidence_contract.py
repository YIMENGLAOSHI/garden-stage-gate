"""Validation for the G0 evidence receipt contract."""

import re
from collections.abc import Mapping


REQUIRED_FIELDS = (
    "source_revision",
    "input_sha256",
    "criterion_version",
    "evidence_receipt_ref",
)


def validate_receipt_contract(receipt, purpose="scientific"):
    """Raise ValueError when a receipt does not satisfy the evidence contract."""
    if purpose not in ("scientific", "test"):
        raise ValueError("purpose must be scientific or test")
    if not isinstance(receipt, Mapping):
        raise ValueError("receipt must be a mapping")
    if purpose == "scientific" and receipt.get("_test_fixture") is True:
        raise ValueError("test fixtures are not scientific evidence")

    missing = [field for field in REQUIRED_FIELDS if field not in receipt]
    if missing:
        raise ValueError("missing required fields: " + ", ".join(missing))

    source_revision = receipt["source_revision"]
    if not isinstance(source_revision, str) or not re.fullmatch(
        r"(?:[0-9a-f]{40}|[0-9a-f]{64})", source_revision
    ):
        raise ValueError("source_revision must be a full lowercase Git commit SHA")

    input_sha256 = receipt["input_sha256"]
    if not isinstance(input_sha256, str) or not re.fullmatch(
        r"[0-9a-f]{64}", input_sha256
    ):
        raise ValueError("input_sha256 must be 64 lowercase hexadecimal characters")

    criterion_version = receipt["criterion_version"]
    if (
        not isinstance(criterion_version, str)
        or not criterion_version
        or any(character.isspace() for character in criterion_version)
        or criterion_version.lower() == "latest"
    ):
        raise ValueError("criterion_version must be a fixed, non-empty identifier")

    evidence_receipt_ref = receipt["evidence_receipt_ref"]
    is_local_path = isinstance(evidence_receipt_ref, str) and bool(
        re.match(r"^(?:[A-Za-z]:[\\/]|\\\\|/)", evidence_receipt_ref)
    )
    if (
        not isinstance(evidence_receipt_ref, str)
        or not evidence_receipt_ref.strip()
        or is_local_path
        or (
            purpose == "scientific"
            and evidence_receipt_ref.startswith(("file:", "fixture:", "mock:"))
        )
    ):
        raise ValueError("evidence_receipt_ref must be a stable receipt reference")
