"""Check the Baghdad dossier's JSON interfaces against their published schemas."""

import argparse
import json
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker


SCHEMA_PATH = Path(__file__).resolve().parents[1] / "contracts/baghdad-v1.schema.json"
ARTIFACT_SCHEMAS = {
    "geo/geo-release.json": "geoRelease",
    "civic-work-intake.json": "civicIntake",
    "civic-work-review.json": "civicReview",
    "bundle.json": "publicBundle",
    "deployment/deployment-evidence.json": "deploymentEvidence",
    "public-case-leads.json": "publicLeads",
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("dossier", type=Path)
    args = parser.parse_args()

    try:
        schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
        Draft202012Validator.check_schema(schema)
        formats = FormatChecker(formats=("date", "uri"))
        for relative_path, definition in ARTIFACT_SCHEMAS.items():
            artifact = json.loads((args.dossier / relative_path).read_text(encoding="utf-8"))
            validator = Draft202012Validator(
                {"$defs": schema["$defs"], "$ref": f"#/$defs/{definition}"},
                format_checker=formats,
            )
            for error in validator.iter_errors(artifact):
                parser.exit(1, f"{relative_path} at {error.json_path}: {error.message}\n")
    except (KeyError, OSError, ValueError) as error:
        parser.exit(1, f"Baghdad contract check: {error}\n")
    print(f"Validated {len(ARTIFACT_SCHEMAS)} public Baghdad interfaces")


if __name__ == "__main__":
    main()
