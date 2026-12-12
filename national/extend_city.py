"""Carry the frozen R2 current district inside the longer metro_12y schedule."""

import csv
from pathlib import Path

R2 = Path(__file__).resolve().parents[1] / "studies/city-twins-r2"


def extension():
    with (R2 / "results/baghdad-integrated.csv").open() as f:
        district = next(
            r
            for r in csv.DictReader(f)
            if (r["metropolitan_option"], r["district_option"], r["year"])
            == ("metro_12y", "current", "2046")
        )
    share = float(district["source_allocation_fraction"])
    with (R2 / "metropolitan/results/annual.csv").open() as f:
        years = {int(r["year"]): r for r in csv.DictReader(f) if r["option"] == "metro_12y"}
    prior = years[2046]
    for year in range(2047, 2052):
        row = years[year]
        for name in ("accepted_t", "recovered_t", "disposed_t", "closing_queue_t"):
            if abs(float(row[name]) - float(prior[name])) > 1e-6:
                raise ValueError("Reintegrate changing metropolitan waste quantities")
        removed = share * (
            sum(
                float(row[key])
                for key in ("environmental_capital_usd", "collection_paid_usd", "extra_sorting_usd")
            )
            - float(row["material_sales_usd"])
        )
        total = (
            float(row["net_public_cash_usd"])
            - removed
            + float(district["replacement_district_public_cash_usd"])
        )
        yield dict(
            district,
            year=year,
            source_public_cash_usd=row["net_public_cash_usd"],
            removed_district_environmental_cash_usd=removed,
            integrated_public_cash_usd=total,
            rail_capital_usd=row["rail_capital_usd"],
            rail_annual_grid_gwh=row["rail_grid_gwh"],
            rail_local_workshop_hours=row["allocated_local_package_hours"],
            city_records_host_kwh=row["hosting_facility_kwh"],
            city_records_host_cost_usd=row["hosting_cost_usd"],
            rail_operations_usd=row["rail_operations_usd"],
            rail_renewal_usd=row["rail_renewal_usd"],
            rail_train_km=row["rail_train_km"],
        )


if __name__ == "__main__":
    rows = list(extension())
    with Path(__file__).with_name("city-tail.csv").open("w", newline="") as output:
        writer = csv.DictWriter(output, rows[0].keys(), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
