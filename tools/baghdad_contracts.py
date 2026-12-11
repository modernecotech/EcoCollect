"""Validate the structure of public and restricted Baghdad evidence."""

import json
from pathlib import Path


SCHEMA_PATH = Path(__file__).resolve().parents[1] / "contracts/baghdad-v1.schema.json"
MAX_RESTRICTED_BYTES = 32 * 1024
PUBLIC_ARTIFACTS = {
    "geo/geo-release.json": "geoRelease",
    "civic-work-intake.json": "civicIntake",
    "civic-work-review.json": "civicReview",
    "bundle.json": "publicBundle",
    "deployment/deployment-evidence.json": "deploymentEvidence",
    "public-case-leads.json": "publicLeads",
}


def validators():
    from jsonschema import Draft202012Validator, FormatChecker

    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    Draft202012Validator.check_schema(schema)
    formats = FormatChecker(formats=("date", "uri"))
    return {
        name: Draft202012Validator(
            {"$defs": schema["$defs"], "$ref": f"#/$defs/{name}"},
            format_checker=formats,
        )
        for name in (*PUBLIC_ARTIFACTS.values(), "fieldCase", "fieldReview")
    }


def check_public_dossier(dossier):
    checks = validators()
    for name, definition in PUBLIC_ARTIFACTS.items():
        artifact = json.loads((dossier / name).read_text(encoding="utf-8"))
        error = next(checks[definition].iter_errors(artifact), None)
        if error is not None:
            raise ValueError(f"{name} at {error.json_path}: {error.message}")


def read_restricted(path):
    with path.open("rb") as stream:
        content = stream.read(MAX_RESTRICTED_BYTES + 1)
    if len(content) > MAX_RESTRICTED_BYTES:
        raise ValueError("restricted evidence exceeds 32 KiB")

    def unique_object(pairs):
        result = dict(pairs)
        if len(result) != len(pairs):
            raise ValueError("restricted evidence contains a duplicate JSON member")
        return result

    return content, json.loads(content, object_pairs_hook=unique_object)


def check_restricted_file(path, definition):
    _, record = read_restricted(path)
    error = next(validators()[definition].iter_errors(record), None)
    if error is not None:
        raise ValueError(f"restricted evidence failed the {definition} schema ({error.validator})")
