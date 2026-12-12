"""Replace a declared share of metropolitan environmental accounts with the bounded Baghdad model."""
import csv
import json
import math

def integrate(v1,city,prog,policy,country,summaries,plans):
    with (v1/"results/annual.csv").open() as f:annual=list(csv.DictReader(f))
    allocation=city["reported_t_day"]*365*city["sample_share"]/sum(json.loads((v1/"inputs/baghdad.json").read_bytes())["waste"]["district_t"].values())
    cases={r["id"]:r for r in summaries}
    local={(r["id"],r["year"]):r for r in plans if r["policy"]=="current" and r["prices"]=="base"}
    exchange=country["quote_lcu_per_usd"];result=[]
    for metro in ("reference","recovery","metro_8y","metro_12y"):
        metropolitan=[r for r in annual if r["option"]==metro]
        for option in prog["options"]:
            prior_ar=0;prior_stock=0
            for r in metropolitan[:policy["horizon_years"]]:
                year=int(r["year"]);stress="disrupted" if year==2028 else "normal"
                cid="baghdad-"+option+"-"+stress
                c=cases[cid];l=local[(cid,year)]
                num=lambda k:float(r[k])
                local_ar=c["year_end_receivables_lcu"]
                corrected_pay=l["operator_claim_lcu"]+prior_ar-local_ar
                public_local=(l["ordinary_budget_need_lcu"]-l["operator_cash_received_lcu"]+corrected_pay)/exchange
                removed=(num("environmental_capital_usd")+num("collection_paid_usd")+num("extra_sorting_usd")-num("material_sales_usd"))*allocation
                total=num("net_public_cash_usd")-removed+public_local
                accepted=(1-allocation)*num("accepted_t")+c["accepted_t"]
                recovered=(1-allocation)*num("recovered_t")+c["recovered_formal_t"]
                disposed=(1-allocation)*num("disposed_t")+c["disposed_t"]
                process_loss=c["disposal_and_loss_t"]-c["disposed_t"]
                assert math.isclose(accepted,recovered+disposed+process_loss,abs_tol=.01)
                result.append(dict(metropolitan_option=metro,district_option=option,year=year,local_condition=stress,
                    source_allocation_fraction=allocation,local_closing_receivables_iqd=local_ar,settled_district_invoices_iqd=corrected_pay,
                    source_public_cash_usd=num("net_public_cash_usd"),removed_district_environmental_cash_usd=removed,
                    replacement_district_public_cash_usd=public_local,integrated_public_cash_usd=total,
                    citywide_collected_t=accepted,citywide_recovered_output_t=recovered,citywide_disposed_t=disposed,process_loss_t=process_loss,
                    local_upstream_prevention_and_informal_outside_collection_t=c["generated_t"]-c["accepted_t"]-c["year_end_queue_t"],
                    closing_queue_t=(1-allocation)*num("closing_queue_t")+prior_stock+c["year_end_queue_t"],
                    rail_capital_usd=num("rail_capital_usd"),rail_annual_grid_gwh=num("rail_grid_gwh"),city_records_host_kwh=num("hosting_facility_kwh"),
                    city_records_host_cost_usd=num("hosting_cost_usd"),rail_local_workshop_hours=num("allocated_local_package_hours"),
                    district_truck_km=c["vehicle_km"],district_freshwater_m3=c["freshwater_m3"],district_informal_receipts_iqd=c["informal_receipts_lcu"]))
                prior_ar=local_ar;prior_stock+=c["year_end_queue_t"]
    return result

