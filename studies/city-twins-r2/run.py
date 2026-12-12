"""Build both city editions from local data and versioned configuration."""
import argparse
import calendar
import csv
import gzip
import hashlib
import io
import json
import math
import os
import platform
import tempfile
from collections import Counter
from copy import deepcopy
from pathlib import Path
from statistics import mean
from roads import route_matrix
from operations import operate
from economy import lifecycle,river_stress
from rail_phases import phases

ROOT=Path(__file__).resolve().parent
def read(path):return json.loads(path.read_bytes())
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def save(path,value):path.write_text(json.dumps(value,indent=2,ensure_ascii=False,allow_nan=False)+"\n")
def write_rows(path,rows):
    if not rows:raise ValueError(f"No records for {path}")
    headers=list(dict.fromkeys(k for r in rows for k in r))
    # DictWriter supports variable event schemas; an absent counter means zero in a daily row.
    with path.open("wb") as raw:
        if path.suffix==".gz":dest=gzip.GzipFile(filename="",fileobj=raw,mode="wb",mtime=0,compresslevel=5)
        else:dest=raw
        with io.TextIOWrapper(dest,encoding="utf-8",newline="") as stream:
            w=csv.DictWriter(stream,fieldnames=headers);w.writeheader();w.writerows(rows)

def describe(country,city,p,op,option,stress):
    daily=op["daily"];tx=op["transfers"]
    idx=f"{city['slug']}-{option}-{stress}"
    sums=lambda key:sum(row.get(key,0) for row in daily)
    by=Counter()
    for t in tx:by[t["kind"]]+=t["minor_units"]/100
    return dict(id=idx,city=city["slug"],option=option,stress=stress,currency=country["currency"],
            generated_t=sums("generated_kg")/1000,accepted_t=sums("accepted_kg")/1000,disposed_t=sums("disposed_kg")/1000,
            recovered_formal_t=(sums("dry_sales_kg")+sums("compost_kg"))/1000,informal_t=sums("informal_kg")/1000,
            informal_receipts_lcu=by["material purchases"],vehicle_km=sums("vehicle_km"),queue_tonne_days=sums("closing_queue_kg")/1000,
            year_end_queue_t=daily[-1]["closing_queue_kg"]/1000,year_end_receivables_lcu=daily[-1]["unpaid_minor"]/100,
            partial_invoices=sum(0<i["retained_minor"] and i["first_paid_day"] is not None and i["first_paid_day"]<i["appeal_due_day"] for i in op["invoices"]),
            wage_lcu=by["gross wages"],freshwater_m3=sums("freshwater_m3"),reused_m3=sums("reused_m3"),irrigation_unmet_m3=sums("irrigation_short_m3"),
            disposal_and_loss_t=(sums("disposed_kg")+sums("process_loss_kg"))/1000,
            net_municipal_cash_lcu=by["equipment and training"]+by["invoice settlement"]-by["service fee"],
            net_operator_cash_lcu=by["invoice settlement"]+by["eligible dry sales"]-sum(by[k] for k in ("fuel","gross wages","sorting wages","processing costs","repairs","treatment energy")),
            peak_crew_hours=max(r["crew_hours"] for r in daily),service_days=len(daily))

def stress_tests(city,country,p,route,climate):
    factors={"demand_factor":[.8,1.2],"travel_kmh":[15,30],"invoice_lag_days":[4,21],
            "repair_h":[5,18],"contamination_share":[.08,.33],"recyclate_sell_lcu_kg":[city["recyclate_sell_lcu_kg"]*.65,city["recyclate_sell_lcu_kg"]*1.35]}
    rows=[]
    for field,values in factors.items():
        for value in values:
            local=deepcopy(city);parameters=deepcopy(p)
            (local if field in city else parameters)[field]=value
            for opt in ("current","rehabilitate"):
                op=operate(local,country,parameters,route,climate,opt,"disrupted")
                row=describe(country,local,parameters,op,opt,"disrupted")
                rows.append(dict(parameter=field,value=value,**row))
    return rows

def shared_budget(requests,limits):
    # Ordered allocations make priority and displacement inspectable.
    left=limits.copy();allocations=[]
    for order,resources in requests:
        rate=min([1]+[left[k]/need for k,need in resources.items() if need>0])
        r={k:need*rate for k,need in resources.items()}
        allocations.append(dict(project=order,met_fraction=rate,**r))
        for k,amount in r.items():left[k]-=amount
    return allocations

def run_to(out,cfgdir,include_sensitivity=True,selected_city=None,datadir=None):
    datadir=datadir or ROOT/"data"
    used_data=set();used_configs={"programme.json","policy.json","benchmark-basis.json"}
    p=read(cfgdir/"programme.json"); policy=read(cfgdir/"policy.json")
    summaries=[];sensitivity=[];plans=[];distribution=[];merchants=[];rivers=[];industry=[];national=[];climate_checks=[];digital=[];geom={}
    from evidence import comparisons,facility_holdout,prices
    independent=[]
    v1=ROOT/"metropolitan";rail=None
    city_files=[f for f in sorted(cfgdir.glob("*.json")) if "slug" in read(f)]
    if selected_city:city_files=[f for f in city_files if read(f)["slug"]==selected_city]
    if not city_files:raise ValueError("No matching city configuration")
    for city_file in city_files:
        city=read(city_file);id=city["slug"];co=read(cfgdir/(city["country"]+".json"))
        assert abs(sum(city["materials"])-1)<1e-9 and abs(sum(p["zone_shares"])-1)<1e-9 and abs(sum(p["source_shares"])-1)<1e-9
        used_data.update({id+"-map.json.gz",id+"-weather.json"})
        used_configs.update({city_file.name,city["country"]+".json"})
        route=route_matrix(datadir/(id+"-map.json.gz"),city["origins"]+city["facilities"])
        save(out/(id+"-routes.json"),route);geom[id]=route
        raw=read(datadir/(id+"-weather.json"))
        weather=raw["properties"]["parameter"]
        if (datadir/(id+"-station.json")).exists():
            independent.extend(comparisons(datadir,id,weather));used_data.add(id+"-station.json")
        for code,values in weather.items():
            for m in range(1,13):
                obs=values[f"2025{m:02}"];estimate=mean(values[f"{y}{m:02}"] for y in (2023,2024))
                if raw["header"]["fill_value"] in (obs,values[f"2023{m:02}"],values[f"2024{m:02}"]):raise ValueError("Unresolved weather fill value")
                climate_checks.append(dict(city=id,variable=code,month=m,estimate_2023_24=estimate,heldout_2025=obs,error=estimate-obs,
                    units=raw["parameters"][code]["units"]))
        for option in p["options"]:
            for stress in p["stress"]:
                op=operate(city,co,p,route,weather,option,stress)
                result=describe(co,city,p,op,option,stress);summaries.append(result)
                folder=out/result["id"];folder.mkdir()
                for table,rows in op.items():write_rows(folder/(table+".csv.gz"),rows)
                # Receipts and disposable-income illustrations use explicit and reviewable attribution shares.
                amounts=Counter()
                for txn in op["transfers"]:amounts[txn["kind"]]+=txn["minor_units"]/100
                wages=sum(amounts[k] for k in ("gross wages","sorting wages","handling wages"))
                for j,share in enumerate(p["cohort_shares"]):
                    hh=round(city["households"]*share);gross=wages*p["crew_income_shares"][j]
                    informal=amounts["material purchases"]*p["informal_income_shares"][j]
                    fees=hh*12*co["fee_month_lcu"][j]
                    distribution.append(dict(id=result["id"],cohort=j+1,households=hh,currency=co["currency"],
                        attributed_wages_lcu=gross,alternative_earnings_lcu=gross*p["alternative_earnings_share"],
                        attributed_informal_gross_receipts_lcu=informal,fees_lcu=fees,
                        wage_net_of_alternative_and_fee_per_hh_lcu=(gross*(1-p["alternative_earnings_share"])-fees)/hh))
                for day in op["daily"]:
                    merchants.append(dict(id=result["id"],day=day["day"],refills_issued=day["refills_issued"],units_returned=day["containers_returned"],
                        physical_stock=day["container_stock"],outstanding_customer_units=day["containers_out"],deposit_liability_lcu=day["deposit_liability_lcu"]))
                result["merchant_margin_before_tax_lcu"]=amounts["refill sales"]-sum(amounts[k] for k in ("refill goods","handling wages","shop space","replace damaged container"))
                result["tailpipe_co2_t"]=sum(r["tailpipe_kg_co2"] for r in op["daily"])/1000
                streams,trades=lifecycle(city,co,p,policy,op,option)
                for row in streams:plans.append(dict(id=result["id"],**row))
                for row in trades:industry.append(dict(id=result["id"],**row))
                if id=="baghdad" and stress=="disrupted":
                    used_data.add("tigris.csv")
                    for row in river_stress(datadir/"tigris.csv",policy,op):rivers.append(dict(id=result["id"],**row))
                if option=="rehabilitate" and stress=="disrupted":
                    budget=co["budget_lcu_y"]
                    request=[("district-A",{"lcu":budget*.62,"hours":800,"import_lcu":budget*.08}),
                             ("district-B",{"lcu":budget*.65,"hours":850,"import_lcu":budget*.15})]
                    for priority,order in (("A-first",request),("B-first",list(reversed(request)))):
                        for row in shared_budget(order,{"lcu":budget,"hours":1200,"import_lcu":budget*.20}):
                            national.append(dict(country=city["country"],priority=priority,**row))
                    measured_bytes=sum(f.stat().st_size for f in folder.iterdir())
                    for edition,e in policy["platform_editions"].items():
                        # Provision from measured persistent bytes per scenario and a separately captured calibration run.
                        compute_s=read(cfgdir/"benchmark-basis.json")["cpu_seconds_per_scenario"]
                        cores=max(1,math.ceil(compute_s*e["runs_day"]/(86400*.60)))
                        stored=3*measured_bytes*e["runs_day"]*e["retention_days"]
                        compute_kwh=e["runs_day"]*365*compute_s*40/3.6e6
                        power=(compute_kwh+e["idle_w"]*cores*8760/1000)*1.25
                        digital.append(dict(city=id,edition=edition,modeled_runs_per_day=e["runs_day"],bytes_per_scenario=measured_bytes,
                              cores=cores,storage_gb_three_copies=stored/1e9,egress_mbps=e["users"]*e["read_mbit_user"],facility_kwh=power,
                              cooling_overhead_kwh=power*(1-1/1.25),support_h_year=e["staff_h_month"]*12,
                              electricity_lcu=power*co["electricity_lcu_kwh"],support_lcu=e["staff_h_month"]*12*co["wage_lcu_h"]*2,
                              annual_hardware_replacement_allowance_lcu=(cores*600+stored/1e9*.10)*co["quote_lcu_per_usd"]/5))
        if include_sensitivity:sensitivity.extend(stress_tests(city,co,p,route,weather))
    if "baghdad" in geom:
        rail=read(v1/"inputs/rail.json");used_configs.update({"mobility.json","factory.json"})
        origins=geom["baghdad"]["points"].copy();origins["Baghdad airport"]=rail["network"]["stations"]["Airport-00"]["coordinates"]
        phase,travel=phases(rail,origins,read(cfgdir/"mobility.json"))
        write_rows(out/"rail-phases.csv",phase);write_rows(out/"rail-journeys.csv",travel)
        assert math.isclose(phase[-1]["illustrative_cumulative_installed_usd_m"],rail["cost"]["cost_cases"]["base"]["installed_planning_usd_m"],abs_tol=.001)
        write_rows(out/"regional-water.csv",rivers)
        from factory import manufacture
        batches,maintenance=manufacture(rail,read(cfgdir/"factory.json"))
        write_rows(out/"supplier-months.csv",batches);write_rows(out/"maintenance-years.csv",maintenance)
    for file,rows in [("accounts.csv",plans),("distribution.csv",distribution),("merchants.csv",merchants),("capacity.csv",industry),("finite-national-resources.csv",national),("workload.csv",digital),
                      ("weather-holdout.csv",climate_checks),("sensitivity.csv",sensitivity)]:
        if rows:write_rows(out/file,rows)
    if independent:write_rows(out/"station-comparison.csv",independent)
    if "baghdad" in geom:
        used_data.add("baghdad-stations.csv")
        write_rows(out/"historical-facility-holdout.csv",facility_holdout(datadir))
    write_rows(out/"decision-thresholds.csv",prices(summaries,plans))
    if "baghdad" in geom:
        from integrated import integrate
        bh=next(read(f) for f in city_files if read(f)["slug"]=="baghdad")
        bridge=integrate(v1,bh,p,policy,read(cfgdir/(bh["country"]+".json")),summaries,plans)
        write_rows(out/"baghdad-integrated.csv",bridge)
    save(out/"comparison.json",summaries)
    from workbench import render
    render(out,summaries,geom,plans,industry,climate_checks,{read(f)["slug"]:read(f) for f in city_files})
    files=sorted(f for f in out.rglob("*") if f.is_file())
    save(out/"receipt.json",dict(schema="city-twin.run/2",classification="simulation",sensitivity=include_sensitivity,
             clock="Gregorian",python=platform.python_version(),
             config={name:sha(cfgdir/name) for name in sorted(used_configs)},inputs={name:sha(datadir/name) for name in sorted(used_data)},
             rail_source=sha(v1/"inputs/rail.json") if rail else None,
             metropolitan_exchange={f:sha(v1/f) for f in ("inputs/baghdad.json","results/annual.csv")} if rail else {},core={f.name:sha(f) for f in sorted(ROOT.glob("*.py"))},
             outputs={str(f.relative_to(out)):sha(f) for f in files}))
    print(f"{len(summaries)} city options and stresses, {len(sensitivity)} one-factor sensitivity runs, {len(plans)} policy-year accounts")

if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config-dir",type=Path,default=ROOT/"configs")
    parser.add_argument("--out",type=Path,required=True)
    parser.add_argument("--city",help="Build one configured city edition")
    parser.add_argument("--data-dir",type=Path,default=ROOT/"data")
    parser.add_argument("--quick",action="store_true",help="Omit optional sensitivity campaign")
    args=parser.parse_args()
    if args.out.exists():parser.error("Choose a fresh output directory to preserve earlier releases.")
    args.out.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(dir=args.out.parent) as tmp:
        stage=Path(tmp)/"stage";stage.mkdir()
        run_to(stage,args.config_dir,not args.quick,args.city,args.data_dir)
        os.rename(stage,args.out)

