"""Independent checks of exported data and deterministic replay. Run with Python 3.10+."""
import csv
import hashlib
import json
import math
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT=Path(__file__).resolve().parent
OUT=ROOT/"results"

def read(path):
    return json.loads(path.read_bytes())

def records(name):
    with (OUT/name).open() as stream:
        return list(csv.DictReader(stream))

def check(actual,expected,absolute=.02):
    if not math.isclose(actual,expected,abs_tol=absolute,rel_tol=1e-10):
        raise ValueError(f"{actual} differs from {expected}")

def main():
    cfg=read(ROOT/"scenario.json")
    a=cfg["assumptions"]
    base=read(ROOT/"inputs/rail.json")["cost"]["cost_cases"]["base"]
    summary=read(OUT/"comparison.json")
    annual=records("annual.csv")
    days=records("disrupted-year.csv")
    districts=records("districts.csv")
    sens=records("sensitivity.csv")
    cases=cfg["options"]
    assert len(annual)==len(cases)*cfg["years"]
    assert len(sens)==len(cases)*27
    for name,case in cases.items():
        rows=[r for r in annual if r["option"]==name]
        debt=0.0
        cumulative_hours=0.0
        cash=[]
        for r in rows:
            num=lambda k: float(r[k])
            check(num("opening_queue_t")+num("annual_collection_proxy_t"),num("accepted_t")+num("closing_queue_t"))
            check(num("accepted_t"),num("recovered_t")+num("disposed_t"))
            check(debt+num("collection_invoiced_usd")-num("collection_paid_usd"),num("contractor_closing_receivables_usd"))
            debt=num("contractor_closing_receivables_usd")
            cash_cost=sum(num(k) for k in ("environmental_capital_usd","collection_paid_usd","extra_sorting_usd","hosting_cost_usd","rail_operations_usd","rail_renewal_usd","rail_capital_usd"))
            check(cash_cost-num("material_sales_usd")-num("fare_payment_by_households_usd"),num("net_public_cash_usd"))
            cash.append(num("net_public_cash_usd"))
            cumulative_hours+=num("allocated_local_package_hours")+num("external_package_hours")
        check(cumulative_hours,a["rail_package_total_hours"] if case["rail_build_years"] else 0)
        check(sum(float(r["rail_capital_usd"]) for r in rows),base["installed_planning_usd_m"]*1e6 if case["rail_build_years"] else 0)
        check(max(cash),summary["options"][name]["peak_public_cash_usd"])
        assert sum(c>a["annual_budget_usd"] for c in cash)==summary["options"][name]["years_over_budget"]
        for f,col in ((days,"accepted_t"),(districts,"recovered_t")):
            simulated=next(r for r in rows if int(r["year"])==a["disruption_year"])
            check(sum(float(r[col]) for r in f if r["option"]==name),float(simulated[col]),.3)
        centre=next(r for r in sens if r["option"]==name and r["rail_cost_case"]=="base" and float(r["material_sale_usd_t"])==a["recovery_sale_usd_t"] and float(r["journeys_multiplier"])==1)
        check(float(centre["pv_net_public_cash_usd"]),summary["options"][name]["net_public_cash_pv_usd"])
    receipt=read(OUT/"run-receipt.json")
    for name,digest in receipt["outputs"].items():
        assert hashlib.sha256((OUT/name).read_bytes()).hexdigest()==digest
    with tempfile.TemporaryDirectory() as scratch:
        folder=Path(scratch)
        subprocess.run([sys.executable,"-B",str(ROOT/"study.py"),"--output",str(folder)],check=True)
        replay=read(folder/"run-receipt.json")
        assert replay["outputs"]==receipt["outputs"]
        # Recompute both policies at the published indifference price using the actual model.
        cfg["assumptions"]["recovery_sale_usd_t"]=summary["recovery_cash_break_even_sale_usd_t"]
        cfg["options"]={k:v for k,v in cases.items() if k in ("reference","recovery")}
        alternative=folder/"at-threshold.json"
        alternative.write_text(json.dumps(cfg))
        subprocess.run([sys.executable,"-B",str(ROOT/"study.py"),"--config",str(alternative),"--output",str(folder/"threshold")],check=True)
        compared=read(folder/"threshold/comparison.json")["options"]
        check(compared["reference"]["net_public_cash_pv_usd"],compared["recovery"]["net_public_cash_pv_usd"])
    print("Passed: replay hashes, annual cash and mass balances, payment carry, full railway accounted once, package hours, district and daily totals, price sensitivity and switching-price rerun.")

if __name__=="__main__":
    main()

