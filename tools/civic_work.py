"""Run the versioned Cylinder Seal civic-work intake contract."""

import json
import subprocess


RECORDS = (
    "local_authority",
    "funded_commitment",
    "assignment",
    "independent_verification",
    "receiving_receipt",
    "provider_confirmation",
)


def review_intake(workspace, intake_path, *, offline=False):
    command = ["cargo", "run", "--quiet", "--locked"]
    if offline:
        command.append("--offline")
    command.extend(("-p", "cs-civic-work", "--bin", "ecocollect-review", "--", str(intake_path)))
    output = subprocess.check_output(command, cwd=workspace / "cylinder_seal", text=True, timeout=300)
    return json.loads(output)
