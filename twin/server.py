"""Local AI tools for a reproducible simulation. No field or payment service is connected."""
from typing import Annotated, Any, Literal

from pydantic import Field

from mcp.server import MCPServer
from model import POLICY, SOURCES, simulate

server = MCPServer("Baghdad digital twins", instructions="Label all service, payment and railway outputs as simulated.")
Option = Literal["existing", "rehabilitation", "expansion"]
Shock = Literal["normal", "equipment-failure", "receiving-closure", "budget-cut", "grid-outage", "combined"]


@server.tool()
def twin_inputs() -> dict[str, Any]:
    """Return the published source quantities, provenance and editable policy assumptions."""
    return {"published_inputs": SOURCES, "scenario_assumptions": POLICY}


@server.tool()
def compare_investments(shock: Shock = "normal", district: str = "karrada", trials: int = 128,
                        seed: int = 2025, demand_scale: float = 1, failure_scale: float = 1,
                        funding_scale: float = 1) -> dict[str, Any]:
    """Compare three investments with identical forcing. Multipliers span 0.25–2 and trials span 1–4096."""
    return {"data_class": "simulated", "options": [
        simulate(option, shock, trials, seed, district, demand_scale, failure_scale, funding_scale)[0]
        for option in POLICY["options"]
    ]}


@server.tool()
def inspect_work_order(day_of_year: Annotated[int, Field(ge=1, le=365)], option: Option = "existing", shock: Shock = "normal",
                       district: str = "karrada", trials: int = 128, seed: int = 2025,
                       demand_scale: float = 1, failure_scale: float = 1, funding_scale: float = 1) -> dict[str, Any]:
    """Trace one daily simulated district batch in trial zero, using the same parameters as compare_investments."""
    if not 1 <= day_of_year <= 365:
        raise ValueError("day_of_year must be between 1 and 365")
    _, trace = simulate(option, shock, trials, seed, district, demand_scale, failure_scale, funding_scale)
    return trace[day_of_year-1]


if __name__ == "__main__":
    server.run(transport="stdio")
