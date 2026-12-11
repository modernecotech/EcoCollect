"""Build the scenario comparison used by the CLI and the public service image."""
import json
from pathlib import Path
import sys

from model import OPTIONS, SHOCKS, simulate


def campaign(shock="all", **parameters):
    results, rows = [], []
    for disruption in SHOCKS if shock == "all" else [shock]:
        for option in OPTIONS:
            result, trace = simulate(option, disruption, **parameters)
            results.append(result)
            rows.extend(dict(option=option, shock=disruption, **row) for row in trace)
    return results, rows


def write_dashboard(path, scenarios, orders):
    template = Path(__file__).with_name("dashboard.html").read_text()
    payload = json.dumps({"scenarios": scenarios, "orders": orders}, separators=(",", ":")).replace("<", "\\u003c")
    path.write_text(template.replace("TWIN_DATA", payload))


if __name__ == "__main__":
    write_dashboard(Path(sys.argv[1]), *campaign())
