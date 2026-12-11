#!/usr/bin/env python3
"""Build or verify the real-record Baghdad public evidence dossier."""

import argparse
from decimal import Decimal, ROUND_HALF_UP
import hashlib
import json
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import zipfile

from civic_work import RECORDS, review_intake
from companions import default_workspace, reference, verify_workspace


ROOT = Path(__file__).resolve().parents[1]
BASELINE = ROOT / "data/baghdad/municipal-services-2025.json"
PUBLIC_LEADS = ROOT / "data/baghdad/public-case-leads.json"
PATH_COMPONENT = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]*")


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path, data):
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def run(repo, *command):
    return subprocess.check_output(command, cwd=repo, text=True, timeout=300)


def check_baseline(baseline):
    if baseline["schema"] != "ecocollect.municipal-baseline.v1" or baseline["data_class"] != "public":
        raise ValueError("expected a public municipal baseline")
    if baseline["case_id"] != "baghdad-municipal-services-2025" or baseline["reference_year"] != 2025:
        raise ValueError("unexpected Baghdad baseline case or reference year")
    areas = baseline["reporting_areas"]
    ids = {area["id"] for area in areas}
    if len(areas) != 2 or ids != {"baghdad-mayoralty", "baghdad-outskirts"}:
        raise ValueError("expected separate Baghdad Mayoralty and outskirts rows")
    for area in areas:
        served, total = area["served_population"], area["total_population"]
        if not 0 <= served <= total or not total:
            raise ValueError(f"invalid coverage counts for {area['id']}")
        coverage = (Decimal(served) * 100 / total).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP)
        if coverage != Decimal(area["reported_coverage_percent"]):
            raise ValueError(f"coverage does not agree with source counts for {area['id']}")
        tonnes = Decimal(area["annual_collected_tonnes"])
        if not tonnes.is_finite() or tonnes < 0:
            raise ValueError(f"invalid collected tonnage for {area['id']}")


def check_public_leads(registry, baseline):
    areas = {area["id"] for area in baseline["reporting_areas"]}
    if (
        registry["schema"] != "ecocollect.public-case-leads.v1"
        or registry["data_class"] != "public"
        or registry["baseline_case_id"] != baseline["case_id"]
        or not registry["leads"]
    ):
        raise ValueError("expected a public leads register for this baseline")
    ids = set()
    for lead in registry["leads"]:
        if (
            not PATH_COMPONENT.fullmatch(lead["id"])
            or lead["id"] in ids
            or lead["reporting_area_id"] not in areas
            or lead["status"] != "requires_custodian_confirmation"
            or not lead["sources"]
            or any(not source["url"].startswith("https://") for source in lead["sources"])
        ):
            raise ValueError("invalid or duplicate public lead")
        ids.add(lead["id"])


def member(root, name):
    parts = name.split("/")
    if any(not PATH_COMPONENT.fullmatch(part) for part in parts):
        raise ValueError(f"invalid bundle member {name!r}")
    path = root.joinpath(*parts)
    if path.resolve(strict=True) != path or not path.is_file():
        raise ValueError(f"expected a regular bundle member {name!r}")
    return path


def geo_files(output, geo):
    if geo["schema"] != "geo.release.v1" or geo["city"] != "Baghdad":
        raise ValueError("expected a Baghdad geography release")
    files = ["geo/geo-release.json"]
    statuses = set()
    for layer in geo["layers"]:
        source = member(output / "geo", layer["path"])
        if layer["status"] not in {"observed", "proposed"} or digest(source) != layer["sha256"]:
            raise ValueError(f"invalid layer {layer['path']}")
        collection = read_json(source)
        if collection["type"] != "FeatureCollection" or len(collection["features"]) != layer["feature_count"]:
            raise ValueError(f"feature count differs for {layer['path']}")
        statuses.add(layer["status"])
        files.append(f"geo/{layer['path']}")
    if statuses != {"observed", "proposed"} or len(files) != len(set(files)):
        raise ValueError("geography release must contain distinct observed and proposed layers")
    return files


def verify_archive(archive_file, output, checksums):
    with zipfile.ZipFile(archive_file) as archive:
        if archive.namelist() != sorted(checksums):
            raise ValueError("restore archive inventory differs from the verified bundle")
        for name, checksum in checksums.items():
            if archive.getinfo(name).file_size != member(output, name).stat().st_size:
                raise ValueError(f"restore archive size differs for {name}")
            with archive.open(name) as stream:
                if hashlib.file_digest(stream, "sha256").hexdigest() != checksum:
                    raise ValueError(f"restore archive checksum differs for {name}")


def verify(output):
    bundle_file = output / "bundle.json"
    bundle = read_json(bundle_file)
    if bundle["schema"] != "ecocollect.bundle.v1" or bundle["data_class"] != "public":
        raise ValueError("expected a public dossier bundle")
    names = [entry["path"] for entry in bundle["files"]]
    for entry in bundle["files"]:
        if digest(member(output, entry["path"])) != entry["sha256"]:
            raise ValueError(f"bundle checksum mismatch for {entry['path']}")

    baseline_path = output / "municipal-baseline.json"
    baseline = read_json(baseline_path)
    check_baseline(baseline)
    geo = read_json(output / "geo/geo-release.json")
    expected = ["municipal-baseline.json", "civic-work-intake.json", "civic-work-review.json"]
    expected.extend(geo_files(output, geo))
    if PUBLIC_LEADS.name in names:
        check_public_leads(read_json(output / PUBLIC_LEADS.name), baseline)
        expected.append(PUBLIC_LEADS.name)
    if names != sorted(expected):
        raise ValueError("bundle inventory differs from the case contract")
    review = read_json(output / "civic-work-review.json")
    intake = read_json(output / "civic-work-intake.json")
    deployment = read_json(output / "deployment/deployment-evidence.json")
    archive_file = member(output, "deployment/public-dossier.zip")
    if len({item["case_id"] for item in (bundle, baseline, review, intake, deployment)}) != 1:
        raise ValueError("case IDs differ between producers")
    if (
        intake["schema"] != "civic-work.evidence.v1"
        or intake["records"] != dict.fromkeys(RECORDS)
        or review["schema"] != "civic-work.review.v1"
        or intake["baseline_sha256"] != digest(baseline_path)
        or review["baseline_sha256"] != intake["baseline_sha256"]
        or review["status"] != "awaiting_partner_records"
        or review["missing_records"] != list(RECORDS)
        or review["settlement_status"] != "not_evidenced"
    ):
        raise ValueError("public intake or civic-work review has unsupported case status")
    if (
        deployment["schema"] != "deployment.evidence.v1"
        or deployment["environment"] != "local_existing_host"
        or deployment["scope"] != "public_evidence_bundle"
        or deployment["status"] != "restore_verified"
        or deployment["bundle_sha256"] != digest(bundle_file)
        or deployment["verified_files"] != len(names) + 1
        or deployment["backup_sha256"] != digest(archive_file)
    ):
        raise ValueError("restore receipt differs from the verified bundle")
    checksums = {entry["path"]: entry["sha256"] for entry in bundle["files"]}
    checksums["bundle.json"] = digest(bundle_file)
    verify_archive(archive_file, output, checksums)
    return baseline, geo, review, deployment


def write_report(output, baseline, geo, review, deployment, revisions):
    report = [
        "# Baghdad public evidence dossier",
        "",
        "**Status:** Public baseline verified. Operational case awaits authorised records.",
        "",
        "## Municipal services in 2025",
        "",
        "| Reporting area | Population | Population served | Reported coverage | Annual collected tonnes |",
        "| --- | ---: | ---: | ---: | ---: |",
    ]
    for area in baseline["reporting_areas"]:
        report.append(
            f"| {area['name']} | {area['total_population']:,} | {area['served_population']:,} | "
            f"{area['reported_coverage_percent']}% | {Decimal(area['annual_collected_tonnes']):,.1f} |"
        )
    report.extend([
        "",
        "The two rows are separate published reporting areas. They describe aggregate collection coverage and recorded tonnage.",
        "",
        " · ".join(f"[{source['title']}]({source['url']})" for source in baseline["sources"].values()),
    ])
    if (output / PUBLIC_LEADS.name).is_file():
        report.extend(["", "## Public leads for follow-up", ""])
        for lead in read_json(output / PUBLIC_LEADS.name)["leads"]:
            report.append(f"**{lead['title']}** requires custodian confirmation. {lead['open_question']}")
            report.append("")
            for source in lead["sources"]:
                report.append(f"- {source['date']}. {source['observation']} [{source['title']}]({source['url']})")
        report.extend(["", "The leads stay separate from the operational evidence review."])
    report.extend([
        "",
        "## Geography, civic work and recovery",
        "",
        f"- OpenSourceRail candidate `{geo['candidate_id']}` supplies observed context and the separately labelled proposed railway.",
        f"- Cylinder Seal status `{review['status']}`. Settlement status `{review['settlement_status']}`.",
        f"- OpenSourceDataCentre verified local restore of {deployment['verified_files']} files, including the bundle manifest.",
        "",
        "## Records required for the operational case",
        "",
    ])
    report.extend(f"- {name.replace('_', ' ').capitalize()}" for name in review["missing_records"])
    report.extend(["", "## Companion revisions used", ""])
    report.extend(f"- {repo} `{revision}`" for repo, revision in revisions.items())
    report.extend(["", "[Bundle manifest](bundle.json) · [Restore receipt](deployment/deployment-evidence.json)", ""])
    (output / "README.md").write_text("\n".join(report), encoding="utf-8")


def build(workspace, output):
    if output.exists() or output.is_symlink():
        raise FileExistsError(f"output already exists: {output}")
    output.parent.mkdir(parents=True, exist_ok=True)
    revisions = verify_workspace(workspace)
    source_revision = reference()["geography_source_revision"]

    with tempfile.TemporaryDirectory(prefix=".baghdad-", dir=output.parent) as temporary:
        stage = Path(temporary) / "dossier"
        stage.mkdir()
        baseline_file = stage / "municipal-baseline.json"
        shutil.copyfile(BASELINE, baseline_file)
        baseline = read_json(baseline_file)
        check_baseline(baseline)
        shutil.copyfile(PUBLIC_LEADS, stage / PUBLIC_LEADS.name)
        check_public_leads(read_json(stage / PUBLIC_LEADS.name), baseline)
        intake_file = stage / "civic-work-intake.json"
        write_json(intake_file, {
            "schema": "civic-work.evidence.v1",
            "case_id": baseline["case_id"],
            "baseline_sha256": digest(baseline_file),
            "records": dict.fromkeys(RECORDS),
        })
        run(
            workspace / "OpenSourceRail", "./osr", "gis", "release-baghdad",
            "--source-revision", source_revision, "--output", str(stage / "geo"),
        )
        write_json(stage / "civic-work-review.json", review_intake(workspace, intake_file))
        files = ["municipal-baseline.json", PUBLIC_LEADS.name, "civic-work-intake.json", "civic-work-review.json"]
        files.extend(geo_files(stage, read_json(stage / "geo/geo-release.json")))
        write_json(stage / "bundle.json", {
            "schema": "ecocollect.bundle.v1",
            "case_id": baseline["case_id"],
            "data_class": "public",
            "companion_revisions": revisions,
            "files": [{"path": name, "sha256": digest(stage / name)} for name in sorted(files)],
        })
        run(
            workspace / "OpenSourceDataCentre", "python3", "scripts/restore-evidence-bundle.py",
            str(stage / "bundle.json"), "--output", str(stage / "deployment"),
        )
        write_report(stage, *verify(stage), revisions)
        stage.rename(output)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    subcommands = parser.add_subparsers(dest="command", required=True)
    builder = subcommands.add_parser("build")
    builder.add_argument("--workspace", type=Path)
    builder.add_argument("output", type=Path)
    verifier = subcommands.add_parser("verify")
    verifier.add_argument("--reference", action="store_true", help="Check the canonical bundle against the reference run")
    verifier.add_argument("output", type=Path)
    args = parser.parse_args()

    try:
        if args.command == "build":
            build((args.workspace or default_workspace()).resolve(), args.output.absolute())
        else:
            output = args.output.resolve(strict=True)
            baseline, geo, review, deployment = verify(output)
            if args.reference:
                record = reference()
                bundle = read_json(output / "bundle.json")
                if (
                    digest(output / "bundle.json") != record["bundle_sha256"]
                    or bundle["companion_revisions"] != record["companion_revisions"]
                    or baseline["case_id"] != record["case_id"]
                    or geo["source_revision"] != record["geography_source_revision"]
                    or geo["publication_id"] != record["geography_publication_id"]
                    or review["status"] != record["civic_work_status"]
                    or review["settlement_status"] != record["settlement_status"]
                    or deployment["verified_files"] != record["restore_verified_files"]
                ):
                    raise ValueError("the canonical bundle differs from the checked-in reference run")
    except (OSError, ValueError, KeyError, TypeError, subprocess.SubprocessError, zipfile.BadZipFile) as error:
        parser.exit(1, f"Baghdad dossier: {error}\n")
    print(f"{args.command} complete: {args.output}")


if __name__ == "__main__":
    main()
