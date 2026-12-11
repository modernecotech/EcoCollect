"""Daily coupled service, fleet, funding and hosting simulation. All transactions are synthetic."""

from calendar import monthrange
import csv
from datetime import date, timedelta
import hashlib
import json
from pathlib import Path

import numpy as np


DATA = Path(__file__).with_name("data")
SOURCES = json.loads((DATA / "sources.json").read_bytes())
POLICY = json.loads((DATA / "policies.json").read_bytes())
SHOCKS = ("normal", "equipment-failure", "receiving-closure", "budget-cut", "grid-outage", "combined")
OPTIONS = tuple(POLICY["options"])
YEAR = 365


def weather():
    path = DATA / "weather-2025.csv"
    if hashlib.sha256(path.read_bytes()).hexdigest() != SOURCES["weather"]["processed_sha256"]:
        raise ValueError("weather snapshot digest mismatch")
    with path.open() as stream:
        rows = list(csv.DictReader(stream))
    if [r["date"] for r in rows] != [iso_day(i) for i in range(YEAR)]:
        raise ValueError("weather series must cover each day in calendar order")
    return rows


def iso_day(day):
    return (date(2025, 1, 1) + timedelta(days=int(day))).isoformat()


def simulate(option="existing", shock="normal", trials=128, seed=2025, district="karrada",
             demand_scale=1.0, failure_scale=1.0, funding_scale=1.0):
    tonnes = SOURCES["waste"]["district_t"]
    if option not in OPTIONS or shock not in SHOCKS or district not in tonnes:
        raise ValueError("unknown investment, disruption or municipal district")
    if not 1 <= trials <= 4096 or not 0 <= seed < 2**32:
        raise ValueError("use 1–4096 trials and an unsigned 32-bit seed")
    for factor in (demand_scale, failure_scale, funding_scale):
        if not 0.25 <= factor <= 2:
            raise ValueError("sensitivity multipliers must be between 0.25 and 2")
    p, investment = POLICY, POLICY["options"][option]
    rail, hosting = SOURCES["rail"], SOURCES["hosting"]
    controls = SOURCES["civic"]["controls"]
    scale = tonnes[district] / tonnes["karrada"]
    target = round(tonnes[district] * 1000 * demand_scale)
    rate = p["price_cents_per_kg"]
    capital = round(investment["investment_usd"] * scale * 100)
    budget = round(tonnes[district] * 1000 * rate * p["annual_funding_margin"] * funding_scale *
                   (0.8 if shock in ("budget-cut", "combined") else 1.0))
    roster = round(p["crew_roster"] * scale)
    base_trucks = max(1, round(p["trucks"] * scale))
    max_trucks = base_trucks + round(p["options"]["expansion"]["trucks_added"] * scale)
    train_fleet = rail["working_sets"] + rail["spares"] - 2  # one planned overhaul and one inspection
    climate = weather()
    # Columns correspond to model days, rows to independent stochastic realisations.
    demand_rng, failure_rng, quality_rng = [np.random.default_rng(s) for s in np.random.SeedSequence(seed).spawn(3)]
    cv = p["daily_demand_cv"]
    weights = demand_rng.lognormal(0, np.sqrt(np.log1p(cv**2)), (trials, YEAR))
    cumulative = np.rint(weights.cumsum(axis=1) / weights.sum(axis=1)[:, None] * target).astype("int64")
    demand = np.diff(cumulative, prepend=0, axis=1)
    delayed_days = YEAR + p["dispute_review_days"] + p["payment_lag_days"] + 8
    offline = np.zeros(delayed_days, dtype=bool)
    if shock in ("grid-outage", "combined"):
        offline[180:182] = True
    next_online = np.arange(delayed_days)
    for d in range(delayed_days - 2, -1, -1):
        if offline[d]:
            next_online[d] = next_online[d + 1]

    def zeros():
        return np.zeros(trials, dtype="int64")

    broken_trucks, broken_trains, backlog = zeros(), zeros(), zeros()
    invoice, paid, trip_total, peak_queue, rejected_total = (zeros() for _ in range(5))
    contested, repaired_total, delay_mass_days = zeros(), zeros(), zeros()
    payment_queue = np.zeros((delayed_days, trials), dtype="int64")
    passenger_total, offline_orders, invoice_days = zeros(), zeros(), zeros()
    trace = []
    site_kwh = 0.0
    outage_hours = 0.0
    if controls["allow_payment_without_verification"]:
        raise ValueError("this model requires independent verification before settlement")
    for day, station in enumerate(climate):
        commissioned = day >= investment["lead_days"]
        trucks = base_trucks + round(investment["trucks_added"] * scale) * commissioned
        slots = p["workshop_slots_day"] + investment["repair_slots_added"] * commissioned
        # Complete last day's repair queue before today's failures. Cover train service losses first.
        rail_repair = np.minimum(slots, np.maximum(0, broken_trains - (train_fleet - rail["working_sets"])))
        truck_repair = np.minimum(slots - rail_repair, broken_trucks)
        rail_repair += np.minimum(slots - rail_repair - truck_repair, broken_trains - rail_repair)
        broken_trains -= rail_repair
        broken_trucks -= truck_repair
        repaired_total += truck_repair
        # Draw the same equipment shocks for each option at a given trial count and seed.
        failures = failure_rng.random((trials, max_trucks))
        broken_trucks += ((failures < failure_scale * p["truck_failure_probability"]) &
                          (np.arange(max_trucks) < (trucks - broken_trucks)[:, None])).sum(axis=1)
        failures = failure_rng.random((trials, train_fleet))
        broken_trains += ((failures < failure_scale * p["train_failure_probability"]) &
                          (np.arange(train_fleet) < (train_fleet - broken_trains)[:, None])).sum(axis=1)
        if shock in ("equipment-failure", "combined") and day == 175:
            broken_trucks = np.minimum(trucks, broken_trucks + max(1, trucks // 3))
            broken_trains = np.minimum(train_fleet, broken_trains + 3)
        trips = rail["daily_trips"] * np.minimum(rail["working_sets"], train_fleet - broken_trains) // rail["working_sets"]
        trip_total += trips
        month = int(station["date"][5:7])
        daily_movements = SOURCES["airport"]["monthly_movements"][month-1] / monthrange(2025, month)[1]
        airport_users = daily_movements * rail["airport_rail_share"] + rail["workers_visitors_per_day"]
        passengers = np.rint(airport_users * trips / rail["daily_trips"]
                             + rail["local_boardings_per_call"] * rail["eligible_calls"] * trips).astype("int64")
        passengers = np.minimum(passengers, trips * rail["places_per_train"])
        passenger_total += passengers

        heat_loss = min(p["peak_capacity_loss"], max(0, float(station["tmax_c"]) - p["heat_threshold_c"])
                        * p["capacity_loss_per_hot_degree"])
        # Distribute the weekly roster allowance evenly. This models aggregate shifts.
        staffed = roster * controls["max_hours_per_week"] // (7 * p["crew_per_truck"] * p["hours_per_shift"])
        haul = np.floor(np.minimum(staffed, trucks - broken_trucks) * p["payload_kg"]
                        * p["trips_per_truck_day"] * (1 - heat_loss)).astype("int64")
        receiver = round((p["receiving_kg_day"] + commissioned * investment["receiver_kg_added"]) * scale)
        if shock in ("receiving-closure", "combined") and 175 <= day < 182:
            receiver = 0
        backlog += demand[:, day]
        dispatch = np.minimum.reduce([backlog, haul, (budget - capital - invoice) // rate])
        dispatch = np.minimum(dispatch, receiver)
        rejected = np.where(quality_rng.random(trials) < p["quality_rejection_probability"],
                            np.rint(dispatch * p["rejected_load_fraction"]).astype("int64"), 0)
        accepted = dispatch - rejected
        rejected_total += rejected
        backlog -= accepted
        peak_queue = np.maximum(peak_queue, backlog)
        delay_mass_days += backlog
        due = accepted * rate
        disputed = (quality_rng.random(trials) < p["dispute_probability"]) & (due > 0)
        contested += disputed
        verified_day = next_online[day + 1 + disputed.astype(int) * p["dispute_review_days"]]
        paid_day = next_online[verified_day + p["payment_lag_days"]]
        payment_queue[paid_day, np.arange(trials)] += due
        invoice_days += due * (paid_day - day)
        offline_orders += offline[day] & (due > 0)
        invoice += due
        paid += payment_queue[day]
        downtime = (24 - hosting["battery_hours"] if day == 180 else 24) if offline[day] else 0
        if day and offline[day-1] and not offline[day]:
            downtime = hosting["postgres_restore_seconds"] / 3600
        outage_hours += downtime
        site_kwh += (24 - downtime) * p["it_load_kw"] * hosting["pue"]
        trace.append({
            "date": station["date"], "work_order": f"SIM-{district}-{day+1:03d}", "data_class": "simulated",
            "demand_kg": int(demand[0, day]), "dispatched_kg": int(dispatch[0]), "received_kg": int(accepted[0]),
            "returned_kg": int(rejected[0]), "backlog_kg": int(backlog[0]),
            "workshop_trucks_released": int(truck_repair[0]), "workshop_trains_released": int(rail_repair[0]),
            "train_trips": int(trips[0]), "passenger_journeys": int(passengers[0]), "available_trucks": int(trucks-broken_trucks[0]),
            "site_downtime_hours": downtime, "intake_channel": "offline" if offline[day] else "online",
            "disputed": bool(disputed[0]),
            "receipt_id": f"SIM-RECEIPT-{district}-{day+1:03d}" if due[0] else None,
            "receiving_facility": "SIM-DISTRICT-TRANSFER" if due[0] else None,
            "reviewer": "SIM-INDEPENDENT-REVIEWER" if due[0] else None,
            "appeal_resolved_in_window_on": iso_day(verified_day[0]) if disputed[0] and verified_day[0] < YEAR else None,
            "payment_reference": f"SIM-PAY-{district}-{day+1:03d}" if due[0] and paid_day[0] < YEAR else None, "verification_due_on": iso_day(verified_day[0]) if due[0] else None,
            "verified_in_window_on": iso_day(verified_day[0]) if due[0] and verified_day[0] < YEAR else None,
            "settlement_due_on": iso_day(paid_day[0]) if due[0] else None,
            "settled_in_window_on": iso_day(paid_day[0]) if due[0] and paid_day[0] < YEAR else None,
            "invoice_cents": int(due[0]), "settled_today_cents": int(payment_queue[day, 0]),
        })
    if (np.any(invoice // rate + backlog != target) or np.any(invoice + capital > budget)
        or np.any(paid + payment_queue[YEAR:].sum(axis=0) != invoice)):
        raise ArithmeticError("mass or cash ledger failed reconciliation")
    train_km = trip_total * rail["route_km"]
    metrics = {
        "received_t": invoice / rate / 1000, "closing_backlog_t": backlog / 1000,
        "peak_backlog_t": peak_queue / 1000, "backlog_tonne_days": delay_mass_days / 1000,
        "returned_t": rejected_total / 1000, "repair_jobs": repaired_total, "disputed_orders": contested,
        "settled_usd": paid / 100, "pending_usd": (invoice-paid) / 100,
        "committed_including_capital_usd": (invoice + capital) / 100,
        "rail_cancelled_trips": YEAR * rail["daily_trips"] - trip_total,
        "invoice_weighted_settlement_delay_days": np.divide(invoice_days, invoice, out=np.zeros(trials), where=invoice>0),
        "offline_orders_replayed": offline_orders,
        "rail_passenger_journeys": passenger_total,
        "rail_net_fares_iqd": np.rint(passenger_total * rail["paying_share"] * rail["posted_fare_iqd"]
                                      * rail["net_fare_fraction"]),
        "rail_offered_places": trip_total * rail["places_per_train"],
        "rail_energy_mwh": train_km * rail["annual_energy_gwh"] * 1000 / rail["annual_train_km"],
    }
    return {
        "schema": "ecocollect.baghdad-digital-twin.v1", "data_class": "simulated", "district": district,
        "option": option, "shock": shock, "trials": trials, "seed": seed, "annual_input_t": target / 1000,
        "sensitivity": {"demand_scale": demand_scale, "failure_scale": failure_scale, "funding_scale": funding_scale},
        "investment": {"order": "SIM-INV-" + option, "quoted_usd": capital / 100,
                       "authorised_on": iso_day(0) if capital else None,
                       "delivery_and_inspection_on": iso_day(investment["lead_days"]) if capital else None,
                       "repair_slots_added": investment["repair_slots_added"],
                       "trucks_added": round(investment["trucks_added"] * scale),
                       "receiving_kg_per_day_added": round(investment["receiver_kg_added"] * scale)},
        "funding_usd": budget / 100, "capital_usd": capital / 100,
        "hosting": {"downtime_hours": outage_hours, "facility_kwh": site_kwh,
                    "electricity_usd": site_kwh * hosting["usd_per_kwh"]},
        "outcomes": {k: dict(zip(("p05", "p50", "p95"), np.quantile(v, [.05, .5, .95]).round(3).tolist()))
                     for k, v in metrics.items()},
    }, trace
