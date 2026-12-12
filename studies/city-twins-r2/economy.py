"""Project, operator, household, fiscal, production and environmental satellite accounts."""
import calendar
import csv
import math
from collections import Counter

def production(capex,country,policy):
    settings=policy["industries"]; trades=[]
    for i,(name,share) in enumerate(settings["capital_shares"].items()):
        requested=settings["package_hours"][i] if capex else 0
        supply=max(0,settings["capacity_hours"][i]-settings["depot_competing_hours"][i])
        local=min(supply,requested)
        local_share=(local/requested*(1-country["equipment_import_share"])) if requested else 0
        award=capex*share
        origin_local=award*local_share
        trades.append(dict(capability=name,package_lcu=award,required_h=requested,local_h=local,external_h=requested-local,
            training_gap_h=max(0,requested-local),domestic_value_lcu=origin_local,imports_lcu=award-origin_local,
            wage_component_lcu=origin_local*settings["domestic_wage_share_of_local_value"]))
    assert abs(sum(t["package_lcu"] for t in trades)-capex)<.01
    return trades

def lifecycle(city,country,prog,settings,op,option):
    exchange=country["quote_lcu_per_usd"]
    capex=prog["options"][option]["capex_usd"]*exchange
    trades=production(capex,country,settings)
    transactions=op["transfers"]; days=op["daily"]
    by_kind=Counter()
    for t in transactions:by_kind[t["kind"]]+=t["minor_units"]/100
    monthly_fees=by_kind["service fee"]
    wages=by_kind["gross wages"]+by_kind["sorting wages"]
    annual_claim=sum(x["minor_units"] for x in op["invoices"])/100
    annual_receipt=by_kind["invoice settlement"]
    unpaid=annual_claim-annual_receipt
    operating_cost=sum(by_kind[k] for k in ("gross wages","sorting wages","processing costs","fuel","repairs","treatment energy"))
    margin=annual_claim+by_kind["eligible dry sales"]-operating_cost
    recurring_maintenance=capex*.025
    life=settings["asset_life_years"]; horizon=settings["horizon_years"]
    streams=[]
    for policy,module in settings["national_modules"].items():
      for prices,price_factor in (("base",1.),("import_stress",settings["import_fx_stress"])):
        debt=[];opening_receivables=0
        for idx in range(horizon):
            capital_year=idx%life==0
            domestic=sum(r["domestic_value_lcu"] for r in trades) if capital_year else 0
            imports=sum(r["imports_lcu"] for r in trades)*price_factor if capital_year else 0
            investment=domestic+imports
            draw=investment*module["loan_share"]
            if draw:debt.append([draw,draw/settings["loan_years"]])
            interest=sum(v[0]*country["annual_interest"] for v in debt)
            principal=0
            for v in debt:
                pay=min(v);principal+=pay;v[0]-=pay
            tax=max(0,margin)*module["tax_rate"]
            # Public participation distributes only after tax; recipients' cash is a transfer.
            enterprise=max(0,margin-tax)*module["public_enterprise_share"]
            dividend=enterprise*module["distribute_share"]
            resource=investment*module["resource_fund_share"]
            civic=wages*module["civic_share"]
            residual=0
            if idx+1==horizon:
                age=idx%life+1
                residual=investment if age==0 else (sum(r["domestic_value_lcu"]+r["imports_lcu"]*price_factor for r in trades)
                         *(settings["salvage_fraction"]+(1-settings["salvage_fraction"])*max(0,1-age/life)))
            # Prior-year unpaid claims settle at the start of the next year in this repeated-year scenario.
            cash_to_operator=annual_receipt+opening_receivables
            closing_receivables=opening_receivables+annual_claim-cash_to_operator
            fiscal_cash=(investment+cash_to_operator+recurring_maintenance+interest+principal+dividend
                         -draw-resource-tax-enterprise-monthly_fees)
            streams.append(dict(year=prog["year"]+idx,policy=policy,prices=prices,currency=country["currency"],
                 capital_lcu=investment,maintenance_lcu=recurring_maintenance,operating_resource_proxy_lcu=operating_cost,
                 resource_fund_lcu=resource,loan_draw_lcu=draw,interest_lcu=interest,principal_lcu=principal,
                 closing_debt_lcu=sum(v[0] for v in debt),operator_claim_lcu=annual_claim,operator_cash_received_lcu=cash_to_operator,
                 operator_margin_before_tax_lcu=margin,operator_closing_receivables_lcu=closing_receivables,
                 household_fees_lcu=monthly_fees,worker_wages_lcu=wages,civic_wages_within_total_lcu=civic,household_distributions_lcu=dividend,
                 enterprise_transfer_lcu=enterprise,tax_lcu=tax,capital_domestic_value_lcu=domestic,capital_imports_lcu=imports,
                 residual_asset_estimate_lcu=residual,ordinary_budget_need_lcu=fiscal_cash,ordinary_budget_gap_lcu=max(0,fiscal_cash-country["budget_lcu_y"]),
                 crew_ongoing_fte=sum(r["crew_hours"] for r in days)/2000,
                 temporary_local_job_years=sum(t["local_h"] for t in trades)/2000 if capital_year else 0,
                 informal_worker_receipts_lcu=by_kind["material purchases"],avoided_disposal_proxy_kg=sum(r["compost_kg"]+r["dry_sales_kg"] for r in days),
                 discount_factor=(1+settings["discount_rate"])**(-idx-1)))
            assert abs(closing_receivables-unpaid)<.02 and principal>=0
            opening_receivables=closing_receivables
    return streams,trades

def river_stress(path,settings,op):
    # USGS water-year columns begin in October. Calendar-month service demands are aligned by name.
    cfg=settings["regional_water"]; rows=[]
    with path.open() as f: series=list(csv.DictReader(f))
    for record in series:
        storage=cfg["initial_m3"]
        for month in ("Oct","Nov","Dec","Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep"):
            month_num=list(calendar.month_abbr).index(month);year=int(record["water_year"])-(month_num>=10)
            nd=calendar.monthrange(year,month_num)[1]
            raw=float(record[month])*86400*nd
            inflow=raw*cfg["flow_share"]
            day_use=[r["freshwater_m3"] for r in op["daily"] if int(r["date"][5:7])==month_num]
            treatment_need=sum(day_use)/len(day_use)*nd
            start=storage;available=storage+inflow
            environmental=min(available,cfg["environment_m3_day"]*nd);available-=environmental
            urban_need=cfg["municipal_m3_day"]*nd+treatment_need
            urban=min(available,urban_need);available-=urban
            ag=min(available,cfg["irrigation_m3_day"]*nd);available-=ag
            spill=max(0,available-cfg["capacity_m3"]);storage=available-spill
            assert abs(start+inflow-environmental-urban-ag-spill-storage)<1e-5
            rows.append(dict(historical_water_year=year+(month_num>=10),month=month,
                observed_mean_discharge_m3_s=record[month],hypothetical_available_share_m3=inflow,municipal_and_wash_m3=urban,
                service_wash_demand_m3=treatment_need,urban_short_m3=urban_need-urban,environment_m3=environmental,
                irrigation_m3=ag,agricultural_shortage_m3=cfg["irrigation_m3_day"]*nd-ag,storage_m3=storage,spill_m3=spill))
    return rows

