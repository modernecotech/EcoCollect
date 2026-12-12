"""Replay the metropolitan planning comparison using only the Python standard library."""
import argparse
import calendar
import csv
import hashlib
import json
import math
import platform
from collections import Counter, defaultdict
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent
INPUT = ROOT / "inputs"


def read(path):
    return json.loads(path.read_bytes())


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def save(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2, allow_nan=False) + "\n")


def table(path, rows):
    with path.open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=rows[0])
        writer.writeheader()
        writer.writerows(rows)


def simulate(name, option, cfg, waste, rail, policy, weather, hosting):
    a = cfg["assumptions"]
    start = cfg["start_year"]
    build = option["rail_build_years"]
    upgrade = option["upgrade"]
    total_t = sum(waste.values())
    cap = policy["options"]["rehabilitation"]["investment_usd"] * total_t / waste["karrada"]
    ratio = a["improved_recovery_share"] if upgrade else a["material_recovery_share"]
    margin = a["improved_margin"] if upgrade else a["capacity_margin"]
    base = rail["cost"]["cost_cases"]["base"]
    service = rail["cost"]["service"]
    rail_hours = rail["civil"]["workforce"]["paid_deck_and_casting_hours"]
    rate = rail["cost"]["discount_rate"]
    tonnes_per_truck_day = policy["trips_per_truck_day"] * policy["payload_kg"] / 1000
    service_price = policy["price_cents_per_kg"] * 10
    trucks = math.ceil(total_t * margin / 365 / tonnes_per_truck_day)
    balances = {district: 0.0 for district in waste}
    due = defaultdict(float)
    opening_debt = 0.0
    invoice_seq = 0
    annual, daily, by_area = [], [], []
    outage = date.fromisoformat(f"{a['disruption_year']}-{a['hosting_outage_start']}")
    restart = outage + timedelta(days=a["hosting_outage_days"])
    closure = date.fromisoformat(f"{a['disruption_year']}-{a['closure_start']}")
    for i in range(cfg["years"]):
        year = start + i
        n = 365 + calendar.isleap(year)
        opening_stock = sum(balances.values())
        sums = Counter()
        area = {district: Counter() for district in waste}
        construction = 0 < build and i < build
        rail_on = build > 0 and i >= build
        ops_age = i - build + 1
        for d in range(n):
            day = date(year, 1, 1) + timedelta(days=d)
            key = day.strftime("%m-%d")
            temp = weather.get(key, weather["02-28"])
            heat = min(policy["peak_capacity_loss"], max(0, temp - policy["heat_threshold_c"]) * policy["capacity_loss_per_hot_degree"])
            closed = closure <= day < closure + timedelta(days=a["closure_days"])
            offline = outage <= day < restart
            flows = Counter()
            for district, tonnes in waste.items():
                mean = tonnes / n
                # Difference of cumulative floors preserves the reported annual kilograms.
                incoming = ((d + 1) * tonnes * 1000 // n - d * tonnes * 1000 // n) / 1000
                balances[district] += incoming
                fraction = a["alternative_destination_fraction"] if closed and upgrade else float(not closed)
                accepted = min(balances[district], mean * margin * (1 - heat) * fraction)
                balances[district] -= accepted
                recovered = accepted * ratio
                invoice = accepted * service_price
                if invoice > 0:
                    invoice_seq += 1
                    lag = a["settlement_days"] + (a["dispute_extra_days"] if invoice_seq % a["disputed_every_nth_invoice"] == 0 else 0)
                    posted = restart if offline else day
                    pay_day = posted + timedelta(days=lag)
                    due[max(pay_day, restart) if outage <= pay_day < restart else pay_day] += invoice
                    flows["invoices"] += 1
                    flows["offline_invoices"] += int(offline)
                for key_, value in (("incoming_t", incoming), ("accepted_t", accepted), ("recovered_t", recovered),
                                    ("disposed_t", accepted - recovered), ("backlog_tonne_days", balances[district]),
                                    ("invoiced_usd", invoice)):
                    flows[key_] += value
                    area[district][key_] += value
            flows["settled_usd"] = due.pop(day, 0.0)
            sums.update(flows)
            if year == a["disruption_year"]:
                daily.append(dict(option=name, date=day.isoformat(), tmax_c=temp, closure=int(closed),
                                  records_offline=int(offline), **{k:round(flows[k], 3) for k in
                                  ("incoming_t","accepted_t","recovered_t","disposed_t","settled_usd","offline_invoices")},
                                  closing_queue_t=round(sum(balances.values()), 3)))
        debt = sum(due.values())
        assert math.isclose(sums["incoming_t"], total_t, abs_tol=0.001)
        assert math.isclose(opening_stock + total_t, sums["accepted_t"] + sum(balances.values()), abs_tol=0.001)
        assert math.isclose(sums["accepted_t"], sums["recovered_t"] + sums["disposed_t"], abs_tol=0.001)
        assert math.isclose(opening_debt + sums["invoiced_usd"], sums["settled_usd"] + debt, abs_tol=0.01)
        if year == a["disruption_year"]:
            for district in waste:
                by_area.append(dict(option=name, district=district, reported_2025_t=waste[district],
                                    **{k: round(area[district][k], 3) for k in ("accepted_t","recovered_t","backlog_tonne_days")},
                                    closing_queue_t=round(balances[district],3)))
        opening_debt = debt
        rail_capex = base["installed_planning_usd_m"] * 1e6 / build if construction else 0
        rail_operations = base["annual_operations_total_usd_m"] * 1e6 if rail_on else 0
        rail_renewals = sum(r["usd_m"] * 1e6 for r in base["renewals"] if rail_on and r["year"] == ops_age)
        train_km = service["running_train_km_year"] if rail_on else 0
        fares = train_km * a["rail_journeys_per_train_km"] * a["net_fare_usd_per_journey"]
        shop_used = trucks * a["service_technician_hours_per_truck"]
        rail_request = min(a["rail_package_total_hours"], rail_hours) / build if construction else 0
        local_rail_h = min(rail_request, max(0, a["technician_hours_per_year"] - shop_used) * a["qualified_rail_fraction"])
        assert local_rail_h + min(shop_used, a["technician_hours_per_year"]) <= a["technician_hours_per_year"] + 1e-7
        crew_hours = sums["accepted_t"] / tonnes_per_truck_day * policy["crew_per_truck"] * policy["hours_per_shift"]
        env_capex = cap if upgrade and i % a["service_renewal_years"] == 0 else 0
        sorting = sums["accepted_t"] * (a["sorting_extra_usd_t"] if upgrade else 0)
        sales = sums["recovered_t"] * a["recovery_sale_usd_t"]
        records = sums["invoices"]
        it_kwh = (a["host_idle_w"] * 24 * n + records * a["host_seconds_per_record"] / 3600 * a["host_dynamic_w"]) / 1000
        facility_kwh = it_kwh * hosting["pue"]
        host_cost = (facility_kwh * hosting["price"] + a["host_support_hours_per_year"] * a["host_support_usd_h"]
                     + (a["host_equipment_usd"] if i % a["host_replace_years"] == 0 else 0))
        public_cash = (rail_capex + rail_operations + rail_renewals - fares + env_capex + sums["settled_usd"]
                       + sorting - sales + host_cost)
        annual.append(dict(option=name, year=year, construction=int(construction), metro_open=int(rail_on),
                    annual_collection_proxy_t=total_t, opening_queue_t=opening_stock, accepted_t=sums["accepted_t"],
                    recovered_t=sums["recovered_t"], disposed_t=sums["disposed_t"], closing_queue_t=sum(balances.values()),
                    delay_tonne_days=sums["backlog_tonne_days"], environmental_capital_usd=env_capex,
                    collection_invoiced_usd=sums["invoiced_usd"], collection_paid_usd=sums["settled_usd"],
                    contractor_closing_receivables_usd=debt, material_sales_usd=sales, extra_sorting_usd=sorting,
                    collection_crew_hours=crew_hours, implied_civic_roster_min=math.ceil(crew_hours/(52*hosting["weekly_hours"])),
                    crew_wage_component_usd=crew_hours*a["crew_wage_usd_per_hour"],
                    rail_capital_usd=rail_capex, rail_operations_usd=rail_operations, rail_renewal_usd=rail_renewals,
                    rail_train_km=train_km, rail_grid_gwh=rail["cost"]["power"]["annual_grid_gwh"] if rail_on else 0,
                    fare_payment_by_households_usd=fares, standard_deck_job_years=rail_hours/build/2000 if construction else 0,
                    allocated_local_package_hours=local_rail_h, external_package_hours=rail_request-local_rail_h,
                    domestic_package_wage_component_usd=local_rail_h*a["tech_wage_usd_h"],
                    service_workshop_demand_h=shop_used, service_workshop_unfilled_h=max(0,shop_used-a["technician_hours_per_year"]),
                    local_copies_bytes_added=records*a["host_bytes_per_record"]*a["host_copies"], records=records,
                    hosting_facility_kwh=facility_kwh, hosting_cost_usd=host_cost,
                    net_public_cash_usd=public_cash, fiscal_gap_usd=max(0, public_cash-a["annual_budget_usd"]),
                    pv_factor=(1+rate)**(-i-1)))
    return annual, daily, by_area


def run(config_path, out):
    cfg = read(config_path)
    a = cfg["assumptions"]
    if cfg["years"] < 1 or not cfg["start_year"] <= a["disruption_year"] < cfg["start_year"] + cfg["years"]:
        raise ValueError("The disruption year must fall within the study period.")
    for fraction in ("material_recovery_share","improved_recovery_share","alternative_destination_fraction","qualified_rail_fraction"):
        if not 0 <= a[fraction] <= 1:
            raise ValueError(f"{fraction} must be between zero and one.")
    for field in ("service_renewal_years","host_replace_years","disputed_every_nth_invoice"):
        if type(a[field]) is not int or a[field] < 1:
            raise ValueError(f"{field} must be a positive integer.")
    if any(type(v["rail_build_years"]) is not int or not 0 <= v["rail_build_years"] < cfg["years"] for v in cfg["options"].values()):
        raise ValueError("Construction duration must be a nonnegative integer below the study horizon.")
    if not {"reference","recovery"} <= cfg["options"].keys():
        raise ValueError("Include reference and recovery municipal options for the public comparison.")
    if any(isinstance(value,(int,float)) and (not math.isfinite(value) or value < 0) for value in a.values()):
        raise ValueError("Scenario parameters must be finite and nonnegative.")
    refs = read(ROOT/"sources.json")
    for name, ref in refs.items():
        if digest(INPUT/name) != ref["sha256"]:
            raise ValueError("Input changed: " + name)
    district_receipt = read(INPUT/"district-receipt.json")
    assert digest(INPUT/"district-ensemble.json") == district_receipt["outputs"]["scenarios.json"]
    data = read(INPUT/"baghdad.json")
    rail = read(INPUT/"rail.json")
    gis = read(INPUT/"rail.geojson")
    assert rail["publication_id"] == gis["publication_id"]
    assert {f["properties"]["line_id"] for f in gis["features"] if f["properties"]["kind"] == "line"} == set(rail["cost"]["service"]["rolling_stock_lines"])
    waste = data["waste"]["district_t"]
    assert sum(waste.values()) == data["waste"]["reported_total_t"]
    with (INPUT/"weather.csv").open() as stream:
        weather = {r["date"][5:]:float(r["tmax_c"]) for r in csv.DictReader(stream)}
    assert len(weather) == 365
    hours = data["civic"]["controls"]["max_hours_per_week"]
    assert f"max_hours_per_week: {hours}," in (INPUT/"civic.rs").read_text()
    hosting = dict(price=read(INPUT/"hosting-country.json")["energy"]["electricity_price_per_kwh"],
                   pue=read(INPUT/"hosting-site.json")["energy"]["pue"], weekly_hours=hours)
    out.mkdir(parents=True, exist_ok=True)
    annual, daily, districts, summaries = [], [], [], {}
    for name, option in cfg["options"].items():
        rows, days, areas = simulate(name, option, cfg, waste, rail, read(INPUT/"service.json"), weather, hosting)
        annual.extend(rows)
        daily.extend(days)
        districts.extend(areas)
        summaries[name] = dict(net_public_cash_pv_usd=sum(r["net_public_cash_usd"]*r["pv_factor"] for r in rows),
            recovered_pv_t=sum(r["recovered_t"]*r["pv_factor"] for r in rows),
            peak_public_cash_usd=max(r["net_public_cash_usd"] for r in rows),
            years_over_budget=sum(r["fiscal_gap_usd"]>0 for r in rows),
            unfunded_total_usd=sum(r["fiscal_gap_usd"] for r in rows),
            first_full_service_year=next((r["year"] for r in rows if r["metro_open"]),None),
            last_year_unpaid_usd=rows[-1]["contractor_closing_receivables_usd"])
    threshold = None
    if {"reference","recovery"} <= summaries.keys():
        b, r = summaries["reference"], summaries["recovery"]
        extra = r["recovered_pv_t"] - b["recovered_pv_t"]
        if abs(extra) > 1e-6:
            threshold = cfg["assumptions"]["recovery_sale_usd_t"] + (r["net_public_cash_pv_usd"]-b["net_public_cash_pv_usd"])/extra
    from sensitivity import price_grid
    sensitivity = price_grid(annual, cfg, rail)
    table(out/"sensitivity.csv", sensitivity)
    table(out/"annual.csv",annual)
    table(out/"disrupted-year.csv",daily)
    table(out/"districts.csv",districts)
    result = dict(study=cfg["id"],class_of_result="simulation",price_year=cfg["price_year"], options=summaries,
                  recovery_cash_break_even_sale_usd_t=threshold,
                  note="Break-even holds other quantities and prices fixed. This is fiscal cash, excluding unpaid closing invoices, wider benefits and terminal asset value.")
    save(out/"comparison.json",result)
    (out/"scenario.json").write_bytes(config_path.read_bytes())
    from publication import render
    render(out, cfg, rail, gis, data, result, daily, annual, districts, refs)
    hashes = {f:digest(out/f) for f in ("comparison.json","scenario.json","annual.csv","disrupted-year.csv","districts.csv","sensitivity.csv","index.html")}
    save(out/"run-receipt.json",dict(schema="baghdad.standalone-study.v1", config_sha256=digest(config_path),
             source_register_sha256=digest(ROOT/"sources.json"), code={f:digest(ROOT/f) for f in ("study.py","publication.py","sensitivity.py")},
             python=platform.python_version(), input_sha256={k:v["sha256"] for k,v in refs.items()}, outputs=hashes,
             checks=["district tonnes", "weather calendar", "network publication and line IDs", "district ensemble digest",
                     "weekly roster parameter", "annual district-to-city mass", "accepted destinations", "cash and receivables", "shared hours ceiling"]))
    print(out/"index.html")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--config",type=Path,default=ROOT/"scenario.json")
    ap.add_argument("--output",type=Path,default=ROOT/"results")
    args = ap.parse_args()
    run(args.config,args.output)

