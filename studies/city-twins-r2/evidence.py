"""Compare historical observations and describe conditional option switching."""
import csv
import json
from collections import defaultdict
from itertools import combinations
from statistics import mean

def comparisons(root,city,weather):
    station=json.loads((root/(city+"-station.json")).read_bytes())
    months=defaultdict(list);rows=[]
    for day in station["values"]:months[day["date"].replace("-","")[:6]].append(day["tmean_c"])
    for month in range(1,13):
        key=f"2025{month:02}";observed=months[key]
        nasa=weather["T2M"][key];adequate=len(observed)>=15
        rows.append(dict(city=city,month=month,n_station_days=len(observed),comparison_status="assessed" if adequate else "insufficient coverage",
             station_mean_c=mean(observed) if observed else None,reanalysis_monthly_mean_c=nasa,
             station_minus_reanalysis_c=mean(observed)-nasa if adequate else None))
    return rows

def facility_holdout(root):
    with (root/"baghdad-stations.csv").open() as f:sites=list(csv.DictReader(f))
    train=[s for i,s in enumerate(sites) if i%3!=2]
    expectation=mean(float(s["reported_incoming_t_day"])/float(s["design_t_day"]) for s in train)
    return [dict(station=s["historical_station"],classification="held out" if i%3==2 else "fit",
                 observed_t_day=s["reported_incoming_t_day"],estimated_t_day=expectation*float(s["design_t_day"]),
                 observed_less_estimated_t_day=float(s["reported_incoming_t_day"])-expectation*float(s["design_t_day"])) for i,s in enumerate(sites)]

def prices(summaries,plans):
    result=[]
    for city in sorted({r["city"] for r in summaries}):
        for stress in sorted({r["stress"] for r in summaries}):
            sub=[r for r in summaries if r["city"]==city and r["stress"]==stress]
            curves={}
            for case in sub:
                record=[r for r in plans if r["id"]==case["id"] and r["policy"]=="current" and r["prices"]=="base"]
                cost=sum(r["ordinary_budget_need_lcu"]*r["discount_factor"] for r in record)
                burden=case["queue_tonne_days"]*sum(r["discount_factor"] for r in record)
                curves[case["option"]]=(cost,burden)
            intersections={0.}
            for (cost1,burden1),(cost2,burden2) in combinations(curves.values(),2):
                if abs(burden1-burden2)>.01:
                    price=(cost1-cost2)/(burden2-burden1)
                    if price>0:intersections.add(price)
            cut=sorted(intersections)
            for i,left in enumerate(cut):
                right=cut[i+1] if i+1<len(cut) else None
                mid=(left+right)/2 if right is not None else left+max(1,left)
                best=min(curves,key=lambda k:curves[k][0]+mid*curves[k][1])
                result.append(dict(city=city,stress=stress,currency=sub[0]["currency"],from_lcu_per_tonne_day=left,
                     until_lcu_per_tonne_day=right,preferred_inside_interval=best,score_at_sample=curves[best][0]+mid*curves[best][1],
                     sample_value=mid,metric="20-year discounted ordinary-budget cash plus stated value of repeated annual queue burden"))
    return result

