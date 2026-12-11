#!/usr/bin/env python3
"""Review the links in a restricted Baghdad field evidence packet offline."""

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile

from civic_work import RECORDS, review_intake
from companions import REPOSITORIES, default_workspace, verify_workspace


ROOT = Path(__file__).resolve().parents[1]
BASELINE = ROOT / "data/baghdad/municipal-services-2025.json"
ID_PATTERN = re.compile(r"[A-Za-z0-9_.:-]{1,128}")
DIGEST_PATTERN = re.compile(r"[a-f0-9]{64}")
MAX_PACKET_BYTES = 32 * 1024
LINKS = {
    "local_authority": (),
    "funded_commitment": ("local_authority",),
    "assignment": ("local_authority", "funded_commitment"),
    "independent_verification": ("assignment",),
    "receiving_receipt": ("assignment",),
    "provider_confirmation": ("funded_commitment", "assignment", "independent_verification"),
}


def is_identifier(value):
    return isinstance(value, str) and ID_PATTERN.fullmatch(value)


def check_records(records):
    if not isinstance(records, dict) or set(records) != set(RECORDS):
        raise ValueError("include the six named record slots, with null for each missing record")
    record_ids = set()
    for kind, dependencies in LINKS.items():
        record = records[kind]
        if record is None:
            continue
        if (
            not isinstance(record, dict)
            or set(record) != {"id", "custodian_id", "source_sha256", "links"}
            or not is_identifier(record["id"])
            or not is_identifier(record["custodian_id"])
            or not isinstance(record["source_sha256"], str)
            or not DIGEST_PATTERN.fullmatch(record["source_sha256"])
            or not isinstance(record["links"], dict)
            or set(record["links"]) != set(dependencies)
            or any(not is_identifier(link) for link in record["links"].values())
        ):
            raise ValueError(f"invalid metadata or links for {kind}")
        if record["id"] in record_ids:
            raise ValueError(f"duplicate operational record ID in {kind}")
        record_ids.add(record["id"])

    for kind, record in records.items():
        if record is None:
            continue
        for parent, reference in record["links"].items():
            if records[parent] is not None and records[parent]["id"] != reference:
                raise ValueError(f"{kind} points to a different {parent} record")
    verifier, assignment = records["independent_verification"], records["assignment"]
    if verifier is not None and assignment is not None and verifier["custodian_id"] == assignment["custodian_id"]:
        raise ValueError("assignment and independent verification share a declared custodian")


def intake_for(packet):
    baseline = BASELINE.read_bytes()
    baseline_hash = hashlib.sha256(baseline).hexdigest()
    areas = {area["id"] for area in json.loads(baseline)["reporting_areas"]}
    if (
        not isinstance(packet, dict)
        or set(packet) != {"schema", "data_class", "case_id", "reporting_area_id", "baseline_sha256", "records"}
        or packet["schema"] != "ecocollect.field-case.v1"
        or packet["data_class"] != "restricted"
        or not is_identifier(packet["case_id"])
        or packet["reporting_area_id"] not in areas
        or packet["baseline_sha256"] != baseline_hash
    ):
        raise ValueError("expected a restricted field case tied to the Baghdad municipal baseline")
    check_records(packet["records"])
    return {
        "schema": "civic-work.evidence.v1",
        "case_id": packet["case_id"],
        "baseline_sha256": baseline_hash,
        "records": {kind: record["id"] if record else None for kind, record in packet["records"].items()},
    }


def review_case(source, output, workspace):
    repositories = [ROOT, *(base / name for base in (ROOT.parent, workspace) for name in REPOSITORIES)]
    output = output.parent.resolve(strict=True) / output.name
    if any(output.is_relative_to(repo.resolve()) for repo in repositories):
        raise ValueError("write the restricted receipt outside the project checkouts")
    if output.exists() or output.is_symlink():
        raise FileExistsError("choose a new receipt path")
    if not source.is_file():
        raise ValueError("expected a regular field packet file")
    with source.open("rb") as stream:
        raw = stream.read(MAX_PACKET_BYTES + 1)
    if len(raw) > MAX_PACKET_BYTES:
        raise ValueError("field packet exceeds 32 KiB")

    packet = json.loads(raw)
    intake = intake_for(packet)
    verify_workspace(workspace, ("cylinder_seal",))
    with tempfile.TemporaryDirectory(prefix=".ecocollect-field-", dir=output.parent) as temp:
        temporary = Path(temp)
        intake_path = temporary / "intake.json"
        intake_path.write_text(json.dumps(intake), encoding="utf-8")
        review = review_intake(workspace, intake_path, offline=True)
        missing = [kind for kind in RECORDS if intake["records"][kind] is None]
        expected_status = "awaiting_partner_records" if missing else "document_review_required"
        expected_settlement = (
            "not_evidenced" if intake["records"]["provider_confirmation"] is None else "reconciliation_required"
        )
        if (
            review["schema"] != "civic-work.review.v1"
            or review["case_id"] != packet["case_id"]
            or review["baseline_sha256"] != intake["baseline_sha256"]
            or review["missing_records"] != missing
            or review["status"] != expected_status
            or review["settlement_status"] != expected_settlement
        ):
            raise ValueError("the civic-work review disagrees with the restricted intake contract")
        receipt = {
            "schema": "ecocollect.field-case-review.v1",
            "data_class": "restricted",
            "case_id": packet["case_id"],
            "reporting_area_id": packet["reporting_area_id"],
            "packet_sha256": hashlib.sha256(raw).hexdigest(),
            "baseline_sha256": intake["baseline_sha256"],
            "status": expected_status,
            "missing_records": missing,
            "settlement_status": expected_settlement,
        }
        staged = temporary / "receipt.json"
        staged.write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")
        staged.chmod(0o600)
        os.link(staged, output)
    return receipt


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("packet", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--workspace", type=Path)
    args = parser.parse_args()
    try:
        review_case(args.packet, args.output, (args.workspace or default_workspace()).resolve())
    except (OSError, ValueError, TypeError, KeyError, subprocess.SubprocessError) as error:
        parser.exit(1, f"Field intake: {error}\n")
    print("Restricted field review written")


if __name__ == "__main__":
    main()
