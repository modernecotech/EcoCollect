"""A planning-day crowding experiment on the eight published lines, with common requests."""
import csv
import hashlib
import json
import math
from collections import defaultdict,deque
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
OUT=Path(__file__).resolve().parent
def rand(*parts):
    return int.from_bytes(hashlib.sha256(repr(parts).encode()).digest()[:8],"big")/2**64
def run():
    study=json.loads((ROOT/"metropolitan/inputs/rail.json").read_bytes())
    spec=json.loads((OUT/"assumptions.json").read_bytes()); model=study["cost"]
    interval=model["service"]["directional_headway_s"]/60
    capacity=round(model["service"]["nominal_places_per_hour_direction"]*interval/60)
    rows=[];hours=[]
    for name,line in study["network"]["lines"].items():
        for direction in (0,1):
            original=line["station_ids"][::1 if direction==0 else -1]
            # Cut each ring at a declared staging point for one lap per working.
            stations=original+[original[0]] if line["loop"] and original[0]!=original[-1] else original
            n=len(stations);active_minutes=model["service"]["operating_hours_day"]*60
            batches=[]
            for tick in range(round(active_minutes/interval)):
                hour=int(tick*interval//60)+6
                factor=spec["peak_factor"] if hour in (7,8,16,17,18) else 1
                requests=[]
                for i in range(n-1):
                    count=round(spec["base_boardings_per_station_6min"]*factor*(.65+.7*rand(name,stations[i],direction,"density")))
                    # Split each request group between three hypothetical destinations downstream.
                    groups=[count//3,count//3,count-2*(count//3)]
                    requests.append([(i+1+int(rand(name,i,direction,tick,k)*(n-i-1)),qty) for k,qty in enumerate(groups)])
                batches.append(requests)
            for profile,settings in spec["offers"].items():
                queues=[deque() for _ in stations];waiting=[0]*n;requested=boarded=left=minutes=peak=0;workings=0
                for tick,requests in enumerate(batches):
                    for i,groups in enumerate(requests):
                        for dest,num in groups:
                            queues[i].append([dest,num]);waiting[i]+=num;requested+=num
                    offered=tick%settings["every_nth_departure"]==0
                    cancelled=offered and settings["miss_every_nth_working"] and (tick//settings["every_nth_departure"]+1)%settings["miss_every_nth_working"]==0
                    if offered and not cancelled:
                        workings+=1;onboard=0;leave=defaultdict(int)
                        for i in range(n):
                            onboard-=leave[i]
                            while queues[i] and onboard<capacity:
                                dest,num=queues[i][0];take=min(num,capacity-onboard)
                                onboard+=take;boarded+=take;waiting[i]-=take;leave[dest]+=take
                                if take==num:queues[i].popleft()
                                else:queues[i][0][1]-=take
                            peak=max(peak,onboard)
                        assert onboard==0
                    left=sum(waiting);minutes+=left*interval
                    if (tick+1)%round(60/interval)==0:
                        hours.append(dict(line=name,direction=direction,offer=profile,hour_ending=6+int((tick+1)*interval/60),
                            cumulative_requested=requested,cumulative_boarded=boarded,queue_after_last_opportunity=left))
                assert requested==boarded+left and peak<=capacity
                km=workings*line["one_way_km"]
                rows.append(dict(line=name,direction=direction,offer=profile,assumed_requested_journeys=requested,served_journeys=boarded,
                    left_after_final_opportunity=left,queue_person_minutes=minutes,peak_onboard=peak,capacity=capacity,
                    workings=workings,train_km=km,grid_kwh=km*model["power"]["grid_kwh_per_train_km_allowance"]))
    for name,rs in (("planning-day.csv",rows),("hourly.csv",hours)):
        with (OUT/name).open("w",newline="") as f:
            w=csv.DictWriter(f,fieldnames=rs[0]);w.writeheader();w.writerows(rs)
    for line in study["network"]["lines"]:
        for direction in (0,1):assert len({r["assumed_requested_journeys"] for r in rows if r["line"]==line and r["direction"]==direction})==1
    report={}
    for offer in spec["offers"]:
        subset=[r for r in rows if r["offer"]==offer]
        report[offer]={k:sum(r[k] for r in subset) for k in ("assumed_requested_journeys","served_journeys","left_after_final_opportunity","queue_person_minutes","workings","train_km","grid_kwh")}
    (OUT/"comparison.json").write_text(json.dumps(report,indent=2)+"\n")
    print(report)
if __name__=="__main__":run()

