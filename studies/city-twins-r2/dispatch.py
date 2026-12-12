"""Compare a round-robin shift with an OR-Tools allocation for the same archived queue."""
import csv
import gzip
import json
import math
from pathlib import Path
from ortools.sat.python import cp_model
import ortools
ROOT=Path(__file__).resolve().parent

def allocate(city):
    c=json.loads((ROOT/f"configs/{city}.json").read_bytes())
    p=json.loads((ROOT/"configs/programme.json").read_bytes());routes=json.loads((ROOT/f"results/{city}-routes.json").read_bytes())["matrix"]
    with gzip.open(ROOT/f"results/{city}-rehabilitate-disrupted/daily.csv.gz","rt") as f:rows=list(csv.DictReader(f))
    opening=rows[196];shift=rows[197]
    queue=[math.floor(float(opening[f"zone_{i}_queue_kg"])+p["zone_shares"][i]*float(shift["generated_kg"])*c["baseline_gate_share"]) for i in range(3)]
    fleet=int(shift["available_fleet"]); payload=p["vehicle_payload_kg"]
    gate=[int(c["center_capacity_t_day"]*c["center_share"]*1000),int(c["reported_t_day"]*c["sample_share"]*1000*.58*.65)]
    cycle={}; slots={}
    for i,orig in enumerate(c["origins"]):
        for j,site in enumerate(c["facilities"]):
            minutes=math.ceil(60*(p["loading_unload_h"]+p["open_wait_h"]+2*routes[orig][site]["km"]/p["travel_kmh"]))
            hours=min(p["normal_shift_h"],c["shift_hours"] if j==0 else p["secondary_close_hour"]-p["secondary_open_hour"])
            cycle[i,j]=minutes;slots[i,j]=int(60*hours//minutes)
    model=cp_model.CpModel();trucks={};trips={};loads={}
    for lane in slots:
        trucks[lane]=model.new_int_var(0,fleet,"trucks"+str(lane));trips[lane]=model.new_int_var(0,slots[lane]*fleet,"trips"+str(lane))
        loads[lane]=model.new_int_var(0,sum(queue),"kg"+str(lane))
        model.add(trips[lane]<=slots[lane]*trucks[lane]);model.add(loads[lane]<=payload*trips[lane])
    model.add(sum(trucks.values())<=fleet)
    for i,q in enumerate(queue):model.add(sum(loads[i,j] for j in range(2))<=q)
    for j,s in enumerate(gate):model.add(sum(loads[i,j] for i in range(3))<=s)
    # Lexicographic objective: first serve mass, then minimise allocated driving/handling time.
    duration=sum(cycle[l]*trips[l] for l in trips)
    model.maximize((1+fleet*480)*sum(loads.values())-duration)
    solver=cp_model.CpSolver();solver.parameters.num_search_workers=1;solver.parameters.max_time_in_seconds=15
    status=solver.solve(model)
    if status!=cp_model.OPTIMAL:raise RuntimeError(solver.status_name(status))
    avail=gate.copy();remaining=queue.copy();reference=0
    for truck in range(fleet):
        i=truck%3
        j=min(range(2),key=lambda j:(-min(remaining[i],avail[j],payload*slots[i,j]),cycle[i,j]))
        moved=min(remaining[i],avail[j],payload*slots[i,j]);remaining[i]-=moved;avail[j]-=moved;reference+=moved
    best=sum(solver.value(v) for v in loads.values());assert best>=reference
    return dict(city=city,classification="simulated single-shift comparison",solver_version=ortools.__version__,status=solver.status_name(status),
        date=shift["date"],available_trucks=fleet,queued_and_assumed_new_kg=queue,site_limit_kg=gate,
        reference_kg=reference,optimized_kg=best,served_difference_kg=best-reference,
        allocations=[dict(origin=c["origins"][i],site=c["facilities"][j],trucks=solver.value(trucks[i,j]),
                     trips=solver.value(trips[i,j]),kg=solver.value(loads[i,j]),minutes_per_round_trip=cycle[i,j]) for i,j in loads if solver.value(trips[i,j])],
        scope="Starting queue after the closure plus an approximate next-day formal inflow. One lane per truck for this shift; equal assumptions for both allocations. No change to the published annual cash or material accounts.")
if __name__=="__main__":
    destination=ROOT/"dispatch-comparison.json"
    destination.write_text(json.dumps([allocate(c) for c in ("baghdad","kisumu")],indent=2,ensure_ascii=False)+"\n")
    print(destination)

