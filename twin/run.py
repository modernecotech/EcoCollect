"""Run all three investment options and export an offline dashboard, JSON and Parquet."""
import argparse
import hashlib
import json
from importlib.metadata import version
from pathlib import Path
import subprocess
import tempfile

import duckdb

from model import DATA, SHOCKS, SOURCES
from dashboard import campaign, write_dashboard


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--district", choices=list(SOURCES["waste"]["district_t"]), default="karrada")
    parser.add_argument("--shock", choices=(*SHOCKS, "all"), default="all")
    parser.add_argument("--trials", type=int, default=128)
    parser.add_argument("--seed", type=int, default=2025)
    for name in ("demand", "failure", "funding"):
        parser.add_argument(f"--{name}-scale", type=float, default=1)
    args = parser.parse_args()
    output = args.output.resolve()
    if output.exists():
        parser.error("choose a fresh output directory")
    output.parent.mkdir(parents=True, exist_ok=True)
    results, rows = campaign(args.shock, trials=args.trials, seed=args.seed, district=args.district,
                             demand_scale=args.demand_scale, failure_scale=args.failure_scale, funding_scale=args.funding_scale)
    root = Path(__file__).resolve().parent
    with tempfile.TemporaryDirectory(dir=output.parent) as temp:
        stage = Path(temp) / "outputs"
        stage.mkdir()
        (stage / "scenarios.json").write_text(json.dumps(results, indent=2) + "\n")
        source = Path(temp) / "ledger.ndjson"
        source.write_text("".join(json.dumps(r) + "\n" for r in rows))
        with duckdb.connect() as conn:
            ledger = conn.read_json(str(source), format="newline_delimited")
            ledger.write_parquet(str(stage / "work-orders.parquet"), compression="zstd")
            count = conn.read_parquet(str(stage / "work-orders.parquet")).count("*").fetchall()[0][0]
            if count != len(rows):
                raise ValueError("incomplete work-order export")
        write_dashboard(stage / "index.html", results, rows)
        def sha(path):
            return hashlib.sha256(path.read_bytes()).hexdigest()
        paths = [root / "model.py", root / "run.py", root / "dashboard.py", root / "dashboard.html", *sorted(DATA.glob("*"))]
        receipt = {
            "schema": "ecocollect.digital-twin-run.v1", "data_class": "simulated",
            "revision": subprocess.check_output(["git", "-C", root, "rev-parse", "HEAD"], text=True).strip(),
            "seed": args.seed, "trials_per_option": args.trials, "scenario_count": len(results),
            "tools": {name: version(name) for name in ("numpy", "duckdb", "mcp")},
            "inputs": {str(p.relative_to(root)): sha(p) for p in paths},
            "outputs": {p.name: sha(p) for p in sorted(stage.iterdir())},
        }
        (stage / "run-receipt.json").write_text(json.dumps(receipt, indent=2) + "\n")
        stage.rename(output)
    print(f"{len(results)} simulated scenarios and {len(rows)} daily work orders in {output}")


if __name__ == "__main__":
    main()
