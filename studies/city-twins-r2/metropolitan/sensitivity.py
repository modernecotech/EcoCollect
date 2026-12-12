"""Reprice the same physical service ledger under published rail and illustrative market cases."""
from itertools import product


def price_grid(annual, cfg, rail):
    result = []
    a = cfg["assumptions"]
    for name, option in cfg["options"].items():
        subset = [r for r in annual if r["option"] == name]
        construction_years = option["rail_build_years"]
        for case, price, uptake in product(("low","base","high"),
                                           (0,a["recovery_sale_usd_t"],2*a["recovery_sale_usd_t"]),
                                           (0.5,1,1.5)):
            c = rail["cost"]["cost_cases"][case]
            public = []
            for r in subset:
                single = r["net_public_cash_usd"] - r["rail_capital_usd"] - r["rail_operations_usd"] - r["rail_renewal_usd"]
                single += r["material_sales_usd"] - price*r["recovered_t"]
                single += r["fare_payment_by_households_usd"] * (1-uptake)
                if r["construction"]:
                    single += c["installed_planning_usd_m"] * 1e6 / construction_years
                if r["metro_open"]:
                    age = r["year"]-cfg["start_year"]-construction_years+1
                    single += 1e6*(c["annual_operations_total_usd_m"]+sum(x["usd_m"] for x in c["renewals"] if x["year"]==age))
                public.append(single)
            result.append(dict(option=name,rail_cost_case=case,material_sale_usd_t=price,journeys_multiplier=uptake,
                    pv_net_public_cash_usd=sum(x*r["pv_factor"] for x,r in zip(public,subset)),
                    over_budget_years=sum(x>a["annual_budget_usd"] for x in public),peak_public_cash_usd=max(public)))
    return result

