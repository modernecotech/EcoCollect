"""Serve the local study and bounded, sourced counterfactuals over MCP stdio."""
import csv
import gzip
import json
import math
from pathlib import Path
from typing import Any,Literal
from mcp.server import MCPServer
from operations import operate
from run import describe

ROOT=Path(__file__).resolve().parent
server=MCPServer("City development simulations",instructions="Label predictions as simulated. Return currency and study scope. Preserve provenance and adverse findings.")
City=Literal["baghdad","kisumu"]
Investment=Literal["current","rehabilitate","expand"]
Shock=Literal["normal","disrupted"]

def read(p):return json.loads(p.read_bytes())
def named_case(city,opt,shock):
    return next(r for r in read(ROOT/"results/comparison.json") if (r["city"],r["option"],r["stress"])==(city,opt,shock))

@server.tool()
def inputs_and_limits(city:City)->dict[str,Any]:
    """Identify local data, assumptions, upstream methods and unresolved evidence."""
    c=read(ROOT/f"configs/{city}.json")
    return {"city":c,"country":read(ROOT/f"configs/{c['country']}.json"),"register":read(ROOT/"sources.json"),
            "receipt":"results/receipt.json","review_status":"External methodological and participant review pending."}

@server.tool()
def investigate_preference(city:City,stress:Shock,value_per_tonne_day:float)->dict[str,Any]:
    """Find the investment with the lowest discounted public cash plus the supplied queue penalty."""
    if not math.isfinite(value_per_tonne_day) or value_per_tonne_day<0:raise ValueError("Use a finite nonnegative local currency value.")
    with (ROOT/"results/decision-thresholds.csv").open() as f:
        rows=[r for r in csv.DictReader(f) if r["city"]==city and r["stress"]==stress]
    match=next(r for r in rows if float(r["from_lcu_per_tonne_day"])<=value_per_tonne_day and
               (not r["until_lcu_per_tonne_day"] or value_per_tonne_day<float(r["until_lcu_per_tonne_day"])))
    return {"classification":"simulated","result":match,"thresholds":rows,"evidence":"results/decision-thresholds.csv",
            "limitations":"Each decision values municipal cash and queues only. Exact boundaries can tie. Households, water and livelihoods have separate accounts."}

@server.tool()
def trace_invoice(city:City,option:Investment,stress:Shock,service_day:int)->dict[str,Any]:
    """Trace one source day into review, appeal, partial payments and outstanding amount."""
    if not 1<=service_day<=365:raise ValueError("Choose a service day within 1–365.")
    case=named_case(city,option,stress);base=ROOT/"results"/case["id"]
    with gzip.open(base/"invoices.csv.gz","rt") as f:inv=next((r for r in csv.DictReader(f) if int(r["service_day"])==service_day),None)
    if inv is None:return {"classification":"simulated","invoice":None,"scope":case["id"]}
    with gzip.open(base/"transfers.csv.gz","rt") as f:payments=[r for r in csv.DictReader(f) if r["reference"]==inv["id"]]
    return {"classification":"simulated","invoice":inv,"payments":payments,"currency":case["currency"],"source":str(base.relative_to(ROOT))}

@server.tool()
def rerun_option(city:City,option:Investment,stress:Shock,demand_multiplier:float=1,road_speed_kmh:float=22)->dict[str,Any]:
    """Run one fresh, deterministic counterfactual with changed demand or assumed road speed."""
    if not .4<=demand_multiplier<=2 or not 5<=road_speed_kmh<=45:raise ValueError("Demand range is 0.4–2 and road speed range is 5–45 km/h.")
    c=read(ROOT/f"configs/{city}.json");co=read(ROOT/f"configs/{c['country']}.json");p=read(ROOT/"configs/programme.json")
    p.update(demand_factor=demand_multiplier,travel_kmh=road_speed_kmh)
    op=operate(c,co,p,read(ROOT/f"results/{city}-routes.json"),read(ROOT/f"data/{city}-weather.json")["properties"]["parameter"],option,stress)
    return {"classification":"simulated counterfactual","changed_assumptions":{"demand_multiplier":demand_multiplier,"road_speed_kmh":road_speed_kmh},
            "summary":describe(co,c,p,op,option,stress),"reference":named_case(city,option,stress),"receipt":"results/receipt.json"}

if __name__=="__main__":server.run(transport="stdio")

