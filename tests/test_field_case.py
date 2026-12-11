import hashlib
import json
from pathlib import Path
import stat
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
REVIEWER = ROOT / "tools/field-case.py"
CHECKER = ROOT / "tools/check-contracts.py"
BASELINE = ROOT / "data/baghdad/municipal-services-2025.json"
LEADS = ROOT / "data/baghdad/public-case-leads.json"
SLOTS = (
    "local_authority", "funded_commitment", "assignment", "independent_verification",
    "receiving_receipt", "provider_confirmation",
)


class FieldCaseTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory(prefix="ecocollect-field-tests-")
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.receipt = self.root / "receipt.json"
        self.lead = json.loads(LEADS.read_text())["leads"][0]
        self.packet = {
            "schema": "ecocollect.field-case.v1",
            "data_class": "restricted",
            "case_id": self.lead["id"],
            "reporting_area_id": self.lead["reporting_area_id"],
            "baseline_sha256": hashlib.sha256(BASELINE.read_bytes()).hexdigest(),
            "records": dict.fromkeys(SLOTS),
        }

    def packet_file(self, packet):
        source = self.root / "packet.json"
        source.write_text(json.dumps(packet))
        return source

    def review(self, packet):
        return subprocess.run(
            [sys.executable, REVIEWER, self.packet_file(packet), "--output", self.receipt],
            capture_output=True, text=True,
        )

    def check_schema(self, kind, path):
        return subprocess.run(
            [sys.executable, CHECKER, "--kind", kind, path], capture_output=True, text=True,
        )

    def test_public_registry_is_rejected_as_operational_input(self):
        result = self.review(json.loads(LEADS.read_text()))
        self.assertNotEqual(result.returncode, 0)
        self.assertFalse(self.receipt.exists())

    def test_real_lead_with_no_authorised_records_stays_pending(self):
        result = self.review(self.packet)
        self.assertEqual(result.returncode, 0, result.stderr)
        receipt = json.loads(self.receipt.read_text())
        self.assertEqual(receipt["case_id"], self.lead["id"])
        self.assertEqual(receipt["missing_records"], list(SLOTS))
        self.assertEqual(receipt["settlement_status"], "not_evidenced")
        self.assertEqual(self.check_schema("field-review", self.receipt).returncode, 0)
        self.assertEqual(stat.S_IMODE(self.receipt.stat().st_mode), 0o600)
        self.assertNotEqual(self.review(self.packet).returncode, 0)

    def test_mismatched_link_is_rejected_before_review(self):
        # Deliberately mismatched references from the public baseline exercise the link check.
        baseline = self.packet["baseline_sha256"]
        self.packet["records"]["local_authority"] = {
            "id": "baghdad-mayoralty", "custodian_id": "baghdad-mayoralty", "source_sha256": baseline, "links": {},
        }
        self.packet["records"]["funded_commitment"] = {
            "id": self.lead["id"], "custodian_id": "baghdad-mayoralty", "source_sha256": baseline,
            "links": {"local_authority": "baghdad-outskirts"},
        }
        result = self.review(self.packet)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("points to a different local_authority", result.stderr)
        self.assertFalse(self.receipt.exists())

    def test_complete_contract_fixture_reaches_document_review_and_reconciliation(self):
        # The records exist only in this test directory and exercise intake state.
        dependencies = ((), (0,), (0, 1), (2,), (2,), (1, 2, 3))
        records = self.packet["records"]
        for index, (slot, links) in enumerate(zip(SLOTS, dependencies, strict=True)):
            records[slot] = {
                "id": f"test-record-{index}",
                "custodian_id": f"test-custodian-{index}",
                "source_sha256": self.packet["baseline_sha256"],
                "links": {SLOTS[parent]: f"test-record-{parent}" for parent in links},
            }
        self.packet["case_id"] = "contract-test"
        result = self.check_schema("field-case", self.packet_file(self.packet))
        self.assertEqual(result.returncode, 0, result.stderr)
        result = self.review(self.packet)
        self.assertEqual(result.returncode, 0, result.stderr)
        result = self.check_schema("field-review", self.receipt)
        self.assertEqual(result.returncode, 0, result.stderr)
        review = json.loads(self.receipt.read_text())
        self.assertEqual(review["status"], "document_review_required")
        self.assertEqual(review["settlement_status"], "reconciliation_required")
        self.assertEqual(review["missing_records"], [])
        review["settlement_status"] = "not_evidenced"
        self.receipt.write_text(json.dumps(review))
        self.assertNotEqual(self.check_schema("field-review", self.receipt).returncode, 0)

        records["receiving_receipt"]["id"] = records["assignment"]["id"]
        self.receipt = self.root / "duplicate-review.json"
        result = self.review(self.packet)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("duplicate operational record ID", result.stderr)
        self.assertFalse(self.receipt.exists())

    def test_incompatible_packets_fail_without_echoing_private_values(self):
        for changes in (
            {"schema": "ecocollect.field-case.v2"},
            {"records": []},
            {"reversal": "private-provider-reference"},
        ):
            with self.subTest(changes=changes):
                packet = self.packet | changes
                result = self.check_schema("field-case", self.packet_file(packet))
                self.assertNotEqual(result.returncode, 0)
                self.assertNotIn("private-provider-reference", result.stderr)
                self.assertNotEqual(self.review(packet).returncode, 0)
        source = self.packet_file(self.packet)
        source.write_text(source.read_text().replace('"data_class":', '"data_class": "public", "data_class":', 1))
        self.assertNotEqual(self.check_schema("field-case", source).returncode, 0)
        result = subprocess.run(
            [sys.executable, REVIEWER, source, "--output", self.receipt], capture_output=True, text=True,
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("duplicate JSON member", result.stderr)
        self.assertFalse(self.receipt.exists())

    def test_restricted_receipt_cannot_be_written_into_repo(self):
        self.receipt = ROOT / f".{self.root.name}-receipt.json"
        result = self.review(self.packet)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("outside the project checkouts", result.stderr)
