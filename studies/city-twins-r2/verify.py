"""Independently reconcile the exported records and optionally replay into an empty directory."""
import argparse
import csv
import gzip
import hashlib
import json
import math
import subprocess
import sys
import tempfile
from collections import Counter,defaultdict
from pathlib import Path
ROOT=Path(__file__).resolve().parent

def rows(path):
    fn=gzip.open if path.suffix==".gz" else open
    with fn(path,"rt") as f:return list(csv.DictReader(f))
def near(a,b,eps=.02):
    if not math.isclose(a,b,abs_tol=eps,rel_tol=1e-9):raise ValueError((a,b))
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def check(replay):
    out=ROOT/"results";receipt=json.loads((out/"receipt.json").read_bytes())
    for name,sha in receipt["outputs"].items():assert digest(out/name)==sha,name
    for name,sha in receipt["config"].items():assert digest(ROOT/"configs"/name)==sha,name
    for name,sha in receipt["inputs"].items():assert digest(ROOT/"data"/name)==sha,name
    for name,sha in receipt["core"].items():assert digest(ROOT/name)==sha,name
    cases=json.loads((out/"comparison.json").read_bytes())
    for case in cases:
        folder=out/case["id"];days=rows(folder/"daily.csv.gz");inv=rows(folder/"invoices.csv.gz");tx=rows(folder/"transfers.csv.gz");trips=rows(folder/"trips.csv.gz")
        assert len(days)==365 and len(set(i["id"] for i in inv))==len(inv)
        total=lambda key:sum(float(d.get(key,0) or 0) for d in days)
        near(total("generated_kg"),sum(total(c) for c in ("outside_service_kg","informal_kg","prevented_kg","repaired_kg","refill_avoided_kg","accepted_kg"))+float(days[-1]["closing_queue_kg"]))
        near(total("accepted_kg"),sum(total(c) for c in ("compost_kg","dry_sales_kg","disposed_kg","process_loss_kg")))
        near(total("accepted_kg"),sum(float(t["loaded_kg"]) for t in trips),.5)
        near(total("freshwater_m3"),total("wash_discharge_m3")+float(days[-1]["reuse_tank_m3"]))
        cfg=json.loads((ROOT/"configs/programme.json").read_bytes())
        near(cfg["store_capacity_m3"]*.4+total("runoff_m3"),sum(total(c) for c in ("freshwater_m3","environment_m3","irrigation_m3","spill_m3"))+float(days[-1]["storage_m3"]))
        settled=Counter();balance=Counter();truck_hours=Counter()
        for t in tx:
            v=int(t["minor_units"]);balance[t["source"]]-=v;balance[t["destination"]]+=v
            if t["kind"]=="invoice settlement":settled[t["reference"]]+=v
        for i in inv:
            assert 0<=int(i["paid_minor"])<=int(i["minor_units"]) and settled[i["id"]]==int(i["paid_minor"])
        assert sum(balance.values())==0 and balance["municipality"]==int(days[-1]["treasury_minor"])
        near(sum(int(i["minor_units"])-int(i["paid_minor"]) for i in inv),float(days[-1]["unpaid_minor"]))
        for t in trips:truck_hours[(t["day"],t["vehicle"])]+=float(t["hours"])
        assert max(truck_hours.values())<=8.001
        assert all(float(d["storage_m3"])>=0 and float(d["reuse_tank_m3"])>=0 for d in days)
    for stream in rows(out/"accounts.csv"):
        near(float(stream["capital_lcu"]),float(stream["capital_imports_lcu"])+float(stream["capital_domestic_value_lcu"]))
        assert float(stream["closing_debt_lcu"])>=-.01
    phases=rows(out/"rail-phases.csv");assert int(phases[-1]["unique_stations"])==256
    near(float(phases[-1]["route_km"]),350.2544479932635)
    overlays=rows(ROOT/"data/station-membership.csv")
    assert len({r["station_id"] for r in overlays})==256 and sum(r["membership"]=="outside" for r in overlays)==38
    assert len(rows(out/"station-comparison.csv"))==24 and len(rows(out/"sensitivity.csv"))==48
    for guard in ("A-first","B-first"):
        sub=[r for r in rows(out/"finite-national-resources.csv") if r["priority"]==guard]
        for country_id in {r["country"] for r in sub}:
            selected=[r for r in sub if r["country"]==country_id]
            assert sum(float(r["hours"]) for r in selected)<=1200.001
    if replay:
        with tempfile.TemporaryDirectory() as tmp:
            restored=Path(tmp)/"restored"
            subprocess.run([sys.executable,"-B",str(ROOT/"run.py"),"--out",str(restored)],check=True)
            fresh=json.loads((restored/"receipt.json").read_bytes())
            assert fresh["outputs"]==receipt["outputs"] and fresh["inputs"]==receipt["inputs"]
    print(f"Verified {len(cases)} cases, daily records, trip capacity, receipts, transfers, shared resources, source hashes and phase scope.")
if __name__=="__main__":
    ap=argparse.ArgumentParser();ap.add_argument("--replay",action="store_true");check(ap.parse_args().replay)

