import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
import zipfile


BUILDER = Path(__file__).resolve().parents[1] / "tools/baghdad-dossier.py"


class BaghdadDossierTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        directory = tempfile.TemporaryDirectory(prefix="ecocollect-dossier-tests-")
        cls.addClassCleanup(directory.cleanup)
        cls.root = Path(directory.name)
        cls.reference = cls.root / "first"
        cls.replay = cls.root / "second"
        for path in (cls.reference, cls.replay):
            subprocess.run([sys.executable, BUILDER, "build", path], check=True, capture_output=True, text=True)

    def verify(self, path):
        return subprocess.run([sys.executable, BUILDER, "verify", path], capture_output=True, text=True)

    def test_replay_preserves_status_and_every_artifact(self):
        def checksums(root):
            return {
                path.relative_to(root): hashlib.sha256(path.read_bytes()).hexdigest()
                for path in root.rglob("*")
                if path.is_file()
            }

        self.assertEqual(checksums(self.reference), checksums(self.replay))
        self.assertEqual(self.verify(self.reference).returncode, 0)
        review = json.loads((self.reference / "civic-work-review.json").read_text())
        self.assertEqual(review["status"], "awaiting_partner_records")
        self.assertEqual(review["settlement_status"], "not_evidenced")
        self.assertIn("local_authority", review["missing_records"])
        leads = json.loads((self.reference / "public-case-leads.json").read_text())["leads"]
        self.assertIn("karrada-solid-waste-2025", {lead["id"] for lead in leads})

    def test_modified_source_is_rejected(self):
        target = self.root / "changed-source"
        shutil.copytree(self.reference, target)
        source = target / "municipal-baseline.json"
        source.write_bytes(source.read_bytes() + b"\n")
        result = self.verify(target)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("bundle checksum mismatch", result.stderr)

    def test_archive_disagreement_is_rejected_even_with_updated_receipt(self):
        target = self.root / "changed-archive"
        shutil.copytree(self.reference, target)
        deployment = target / "deployment"
        archive_file = deployment / "public-dossier.zip"
        with zipfile.ZipFile(archive_file) as archive:
            files = {name: archive.read(name) for name in archive.namelist()}
        files["municipal-baseline.json"] += b"\n"
        with zipfile.ZipFile(archive_file, "w") as archive:
            for name, content in files.items():
                archive.writestr(name, content)
        receipt_file = deployment / "deployment-evidence.json"
        receipt = json.loads(receipt_file.read_text())
        receipt["backup_sha256"] = hashlib.sha256(archive_file.read_bytes()).hexdigest()
        receipt_file.write_text(json.dumps(receipt))
        result = self.verify(target)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("restore archive size differs", result.stderr)


if __name__ == "__main__":
    unittest.main()
