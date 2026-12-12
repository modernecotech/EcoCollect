"""Trace a shared inspection shop and three separately qualified production packages."""
import math
from collections import Counter
from operations import uniform

def manufacture(rail,cfg):
    count=rail["beam_schedule"]["by_family"]["curved_ugirder"]["girders"]
    plan=cfg["packages"]
    totals={"rail":count,"environment":plan["environment"]["quantity"],"digital":plan["digital"]["quantity"]}
    periods=cfg["construction_months"]; profiles=[]; lifecycle=[]
    for priority in (["rail","environment","digital"],["environment","digital","rail"]):
        tag="-".join(priority)
        pending=Counter();delivered=Counter();imports=Counter();accepted=Counter();ages=[];inventory=Counter()
        for month in range(1,periods+1):
            hours=cfg["inspection_h_month"]
            hours-=cfg["training_h_month"] if month<=cfg["training_months"] else 0
            for sector in priority:
                spec=plan[sector]
                due=totals[sector]*month//periods-totals[sector]*(month-1)//periods
                pending[sector]+=due
                eligible=month>=spec["qualification_month"]
                trials=min(pending[sector],spec["shop_units_month"],int(hours/spec["inspection_h_unit"])) if eligible else 0
                passes=sum(uniform(cfg["seed"],sector,month,n)>=spec["reject_fraction"] for n in range(trials))
                hours-=trials*spec["inspection_h_unit"]
                pending[sector]-=passes
                bought=max(0,pending[sector]-spec["max_backlog"]) if month<periods else pending[sector]
                pending[sector]-=bought;imports[sector]+=bought;accepted[sector]+=passes
                delivered[sector]+=passes+bought
                if passes+bought:ages.append((sector,month,passes+bought))
                profiles.append(dict(priority=tag,month=month,package=sector,units_due=due,local_inspected=trials,
                    first_pass_units=passes,rework_pending_units=trials-passes,imported_accepted_assumed=bought,closing_order_queue=pending[sector],
                    shared_inspection_h=trials*spec["inspection_h_unit"],local_material_cost_usd=passes*spec["unit_usd"]*spec["material_fraction"],
                    imported_content_usd=bought*spec["unit_usd"]+passes*spec["unit_usd"]*spec["imported_input_fraction"],
                    domestic_value_usd=passes*spec["unit_usd"]*(1-spec["imported_input_fraction"]),
                    supplier_training_and_tools_usd=spec["tooling_usd"] if month==1 else 0))
            assert hours>=-1e-8
        for sector,qty in totals.items():assert delivered[sector]==qty==accepted[sector]+imports[sector]
        # Inspect each cohort at the configured anniversary. Repair demand carries if capacity is exhausted.
        outstanding=Counter()
        for y in range(1,cfg["maintenance_years"]+1):
            remaining=cfg["maintenance_h_year"]
            for sector in priority:
                spec=plan[sector];active=sum(q for k,m,q in ages if k==sector and (m-1)//12<y)
                due=sum(q for k,m,q in ages if k==sector and y-(m-1)//12>0 and (y-(m-1)//12)%spec["inspection_interval_y"]==0)
                repairs=round(due*spec["repair_fraction"]);outstanding[sector]+=repairs
                done=min(outstanding[sector],int(remaining/spec["repair_h"]));remaining-=done*spec["repair_h"];outstanding[sector]-=done
                lifecycle.append(dict(priority=tag,year_from_start=y,package=sector,installed_units=active,inspections_due=due,
                    repairs_due=repairs,repairs_done=done,closing_repairs=outstanding[sector],spares_required=done,
                    maintenance_cost_usd=due*spec["inspection_cost_usd"]+done*spec["spare_usd"]))
    return profiles,lifecycle

