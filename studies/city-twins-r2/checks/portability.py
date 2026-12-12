"""Run a second edition from a clean filesystem containing only its local model inputs."""
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
with tempfile.TemporaryDirectory(prefix="kisumu-study-") as tmp:
    d=Path(tmp);(d/"configs").mkdir();(d/"data").mkdir()
    for name in ("run.py","operations.py","economy.py","water.py","roads.py","rail_phases.py","workbench.py","evidence.py"):shutil.copy(ROOT/name,d/name)
    for name in ("programme.json","policy.json","benchmark-basis.json","KE.json","kisumu.json"):shutil.copy(ROOT/"configs"/name,d/"configs"/name)
    for f in (ROOT/"data").glob("kisumu-*"):shutil.copy(f,d/"data"/f.name)
    subprocess.run([sys.executable,"-B",str(d/"run.py"),"--city","kisumu","--out",str(d/"results")],check=True)
    rec=json.loads((d/"results/receipt.json").read_bytes())
    assert rec["rail_source"] is None and not any("baghdad" in k for k in rec["inputs"])
    second=json.loads((d/"results/comparison.json").read_bytes())
    first=[r for r in json.loads((ROOT/"results/comparison.json").read_bytes()) if r["city"]=="kisumu"]
    assert first==second
    expected=json.loads((ROOT/"results/receipt.json").read_bytes())
    for name,sha in rec["outputs"].items():
        if name.startswith("kisumu"):assert expected["outputs"][name]==sha
    (ROOT/"portability-check.json").write_text(json.dumps(dict(city="Kisumu",successful_cases=len(second),sensitivity_runs=24,currency="KES",
        requires_baghdad_data=False,third_party_packages_needed=False,independent_team_observed=False,receipt=rec),indent=2)+"\n")

