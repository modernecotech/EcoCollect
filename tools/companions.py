"""Prepare and check the companion revisions used by the Baghdad reference run."""

import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
import tempfile


ROOT = Path(__file__).resolve().parents[1]
REFERENCE = ROOT / "data/baghdad/reference-run.json"
REPOSITORIES = ("cylinder_seal", "OpenSourceRail", "OpenSourceDataCentre")
COMMIT = re.compile(r"[0-9a-f]{40}")
RAIL_FILES = (
    "/osr",
    "/cities/Baghdad/geo_release.py",
    "/engineering/station_rail/__init__.py",
    "/engineering/station_rail/common.py",
    "/tools/automation/osr-python",
    "/tools/automation/toolchain-release.sh",
)


def git(repo, *args, stdin=None):
    result = subprocess.run(
        ["git", "-C", str(repo), *args], input=stdin, text=True,
        stdout=subprocess.PIPE, check=True, timeout=300,
    )
    return result.stdout.strip()


def reference():
    record = json.loads(REFERENCE.read_text(encoding="utf-8"))
    revisions = record["companion_revisions"]
    if (
        record["schema"] != "ecocollect.reference-run.v1"
        or set(revisions) != set(REPOSITORIES)
        or any(not COMMIT.fullmatch(value) for value in revisions.values())
        or not COMMIT.fullmatch(record["geography_source_revision"])
    ):
        raise ValueError("reference run must pin all three companions and the geography source to exact commits")
    return record


def default_workspace():
    record = reference()
    pins = {**record["companion_revisions"], "geography_source_revision": record["geography_source_revision"]}
    fingerprint = hashlib.sha256(json.dumps(pins, sort_keys=True).encode("utf-8")).hexdigest()
    return ROOT / "build/companions" / fingerprint[:16]


def verify_workspace(workspace, names=REPOSITORIES):
    revisions = reference()["companion_revisions"]
    for name in names:
        repo = workspace / name
        if not repo.is_dir():
            raise ValueError(f"{name} checkout is missing from {workspace}; prepare the companion workspace")
        if git(repo, "rev-parse", "HEAD") != revisions[name]:
            raise ValueError(f"{name} must be checked out at {revisions[name]}")
        if git(repo, "status", "--porcelain", "--untracked-files=no"):
            raise ValueError(f"{name} has tracked edits; prepare a clean companion workspace")
    return {name: revisions[name] for name in names}


def prepare(workspace):
    if workspace.exists() or workspace.is_symlink():
        verify_workspace(workspace)
        return
    record = reference()
    workspace.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix=".ecocollect-companions-", dir=workspace.parent) as temp:
        stage = Path(temp) / "companions"
        stage.mkdir()
        for name, revision in record["companion_revisions"].items():
            repo = stage / name
            repo.mkdir()
            git(repo, "init", "--quiet")
            git(repo, "remote", "add", "origin", f"https://github.com/modernecotech/{name}.git")
            fetch = ["fetch", "--depth=1", "--no-tags"]
            refs = [revision]
            if name == "OpenSourceRail":
                git(repo, "config", "remote.origin.promisor", "true")
                git(repo, "config", "remote.origin.partialclonefilter", "blob:none")
                fetch.append("--filter=blob:none")
                refs.append(record["geography_source_revision"])
                git(repo, "sparse-checkout", "set", "--no-cone", "--stdin", stdin="\n".join(RAIL_FILES) + "\n")
            git(repo, *fetch, "origin", *dict.fromkeys(refs))
            git(repo, "checkout", "--quiet", "--detach", revision)
        verify_workspace(stage)
        stage.rename(workspace)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workspace", type=Path)
    args = parser.parse_args()
    try:
        workspace = (args.workspace or default_workspace()).absolute()
        prepare(workspace)
    except (OSError, TypeError, KeyError, ValueError, subprocess.SubprocessError) as error:
        parser.exit(1, f"Companion workspace: {error}\n")
    print(f"Verified companion workspace: {workspace}")


if __name__ == "__main__":
    main()
