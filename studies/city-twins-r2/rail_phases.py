"""Compare phased access and annual resources on the existing metropolitan alignment."""
import heapq
import math
from collections import defaultdict
from roads import km

def phases(rail, locations, policy):
    net=rail["network"]; cost=rail["cost"]; offers=cost["service"]["rolling_stock_lines"]
    direct=cost["cost_cases"]["base"]["direct_scope_usd_m"]
    phases={"bus_only":[],"two_trunks":["T01","T02"],"trunks_and_middle":["T01","T02","T03","T04","M09"],"full":sorted(offers)}
    assets=[]; journeys=[]
    for name,selected in phases.items():
        stops=sorted(set(s for line in selected for s in net["lines"][line]["station_ids"]))
        route_km=sum(offers[k]["route_km"] for k in selected)
        station_frac=len(stops)/len(net["stations"]); km_frac=route_km/sum(x["route_km"] for x in offers.values())
        active=sum(offers[k]["active_trainsets"] for k in selected)
        fleet_frac=active/cost["service"]["active_trainsets"]
        capex=sum(val*(station_frac if key=="stations_access" else fleet_frac if key=="vehicles" else
                        bool(selected) if key in ("depots_control","tooling_recovery") else km_frac)
                  for key,val in direct.items())
        capex*=cost["cost_cases"]["base"]["installed_planning_usd_m"]/sum(direct.values())
        traction=sum(offers[k]["running_train_km_day"]*365 for k in selected)*cost["power"]["grid_kwh_per_train_km_allowance"]/1e6
        assets.append(dict(phase=name,active_lines=" ".join(selected),unique_stations=len(stops),route_km=route_km,working_sets=active,
             reserve_sets=math.ceil(fleet_frac*cost["service"]["reserve_trainsets"]),depot_allowances=cost["service"]["depot_allowances"] if selected else 0,
             illustrative_cumulative_installed_usd_m=capex,annual_traction_gwh=traction,
             station_land_envelope_ha=len(stops)*policy["station_ha"],actual_displaced_households=None))
        graph=defaultdict(list)
        for line in selected:
            meta=net["lines"][line]; ids=meta["station_ids"]; ch=meta["station_chainage_km"]
            edges=[(a,b,abs(ch[b]-ch[a])) for a,b in zip(ids,ids[1:])]
            if meta["loop"]:edges.append((ids[-1],ids[0],max(0,meta["one_way_km"]-abs(ch[ids[-1]]-ch[ids[0]]))))
            for a,b,dist in edges:
                h=dist/policy["rail_run_kmh"]*60+policy["dwell_minutes"]
                graph[(a,line)].append(((b,line),h));graph[(b,line)].append(((a,line),h))
        for sid in stops:
            onsite=set(net["stations"][sid]["lines"])&set(selected)
            for left in onsite:
                for right in onsite-{left}:graph[(sid,left)].append(((sid,right),policy["transfer_minutes"]+policy["headway_minutes"]/2))
        for home,coords in locations.items():
            paths={};queue=[]
            for sid in stops:
                distance=km(coords,net["stations"][sid]["coordinates"])*policy["access_detour"]
                feeder=min(distance/policy["walk_kmh"]*60,policy["feeder_wait_minutes"]+distance/policy["feeder_kmh"]*60)
                for line in set(net["stations"][sid]["lines"])&set(selected):
                    if distance<=policy["max_feeder_km"]:
                        node=(sid,line,False);paths[node]=feeder+policy["headway_minutes"]/2;heapq.heappush(queue,(paths[node],node))
            while queue:
                duration,node=heapq.heappop(queue)
                if duration>paths[node]:continue
                for target,w in graph[node[:2]]:
                    nxt=(*target,node[2] or target[0]!=node[0])
                    if duration+w<paths.get(nxt,math.inf):paths[nxt]=duration+w;heapq.heappush(queue,(paths[nxt],nxt))
            for dest,point in locations.items():
                if home==dest:continue
                bus=policy["bus_wait_minutes"]+km(coords,point)*policy["bus_detour"]/policy["bus_kmh"]*60
                best=math.inf
                for (sid,line,moved),t in paths.items():
                    if not moved:continue
                    leg=km(point,net["stations"][sid]["coordinates"])*policy["access_detour"]
                    if leg<=policy["max_feeder_km"]:
                        best=min(best,t+min(leg/policy["walk_kmh"]*60,policy["feeder_wait_minutes"]+leg/policy["feeder_kmh"]*60))
                # A walk-only or direct bus alternative is available at every phase.
                direct_time=min(bus,km(coords,point)*policy["access_detour"]/policy["walk_kmh"]*60)
                journeys.append(dict(phase=name,origin=home,destination=dest,current_minutes=direct_time,best_minutes=min(best,direct_time),
                                     rail_or_feeder_minutes=best if math.isfinite(best) else None,
                                     saving_min=max(0,direct_time-best) if math.isfinite(best) else 0))
    return assets,journeys

