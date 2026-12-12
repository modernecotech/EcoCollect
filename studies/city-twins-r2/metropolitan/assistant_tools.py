"""Read-only MCP tools for the released city study. Run with mcp==2.3.0."""
import csv
import json
from pathlib import Path
from typing import Any, Literal
from mcp.server import MCPServer

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "results"
server = MCPServer("Baghdad metropolitan study", instructions="Identify simulated values, units, calendar and conditional assumptions. Cite the returned sources.")

@server.tool()
def source_register() -> dict[str, Any]:
    """Inspect the input sources and simulation assumptions for these results."""
    return {"sources": json.loads((ROOT/"sources.json").read_bytes()),
            "configuration": json.loads((ROOT/"scenario.json").read_bytes())}

@server.tool()
def inspect_account(option: str, year: int) -> dict[str, Any]:
    """Read a single option-year from the annual cash, labour, material and energy accounts."""
    with (OUT/"annual.csv").open() as stream:
        row = next((r for r in csv.DictReader(stream) if r["option"] == option and int(r["year"]) == year), None)
    if row is None:
        raise ValueError("Unknown option or year. See source_register for the supported settings.")
    return {"classification":"simulated","row":row,"source":"results/annual.csv","receipt":"results/run-receipt.json"}

@server.tool()
def challenge_recovery(sale_usd_per_tonne: float) -> dict[str, Any]:
    """What sale price would reverse the fiscal ranking of recovery and reference collection?"""
    import math
    if not math.isfinite(sale_usd_per_tonne) or sale_usd_per_tonne < 0:
        raise ValueError("Use a finite, nonnegative price.")
    study = json.loads((OUT/"comparison.json").read_bytes())
    threshold = study["recovery_cash_break_even_sale_usd_t"]
    options = study["options"]
    discounted_additional_t = options["recovery"]["recovered_pv_t"] - options["reference"]["recovered_pv_t"]
    return {"classification":"conditional simulation","threshold_usd_t":threshold,
            "sale_usd_t":sale_usd_per_tonne,
            "recovery_minus_reference_public_cash_pv_usd":(threshold-sale_usd_per_tonne)*discounted_additional_t,
            "holds_fixed":"Material volumes, costs, service performance and other receipts.",
            "source":"results/comparison.json"}

if __name__ == "__main__":
    server.run(transport="stdio")

