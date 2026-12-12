"""Route bounded service loads, pay invoices, and carry physical and financial balances."""
import calendar
import hashlib
import math
import random
from collections import Counter,defaultdict
from datetime import date,timedelta
from water import water_day


def uniform(seed,*parts):
    tag="/".join(map(str,(seed,*parts))).encode()
    return int.from_bytes(hashlib.sha256(tag).digest()[:8],"big")/2**64


def operate(city,country,p,route,climate,option,stress):
    opt=p["options"][option]; shock=p["stress"][stress]
    year=p["year"]; days=365+calendar.isleap(year); seed=p["seed"]
    upgrade=opt["upgrade"]; origins=city["origins"]; receivers=city["facilities"]
    fleet=p["fleet"]+opt["trucks_added"]
    base=city["reported_t_day"]*1000*city["sample_share"]
    gross=base/(city["baseline_gate_share"] if city["anchor"]=="collected" else 1)
    organic,dry,_=city["materials"]
    bypass=organic*p["food_prevention"]+dry*(p["informal_share_dry"]+p["repair_share_dry"]+p["refill_share_dry"])
    access=min(1,city["baseline_gate_share"]/(1-bypass)+(.04 if upgrade else 0))
    queue=[[0.,0.,0.] for _ in origins]
    roster=[origins[i%len(origins)] for i in range(fleet)]
    repairs=[0.]*fleet
    price=country["quote_lcu_per_usd"]*p["municipal_fee_lcu_per_t_usd_basis"]/1000
    storage=p["store_capacity_m3"]*.4; tank=0.
    shop_stock=2400; initial_stock=shop_stock; issued=broken=purchased=0; returns=defaultdict(int)
    tx=[]; invoices=[]; open_invoices=[]; trips=[]; rows=[]; events=[]; cohorts=[]; flows=[]
    receipts=[]; daily_totals=Counter(); treasury=0; payments=0; paid_total=0; overdue=0
    # Use integer hundredths of a scenario currency unit for all settlements.
    def transfer(day,src,dst,kind,amount,ref=""):
        nonlocal treasury
        cents=round(amount*100)
        if cents<=0:return 0
        tx.append(dict(day=day,source=src,destination=dst,kind=kind,minor_units=cents,reference=ref))
        if src=="municipality":treasury-=cents
        if dst=="municipality":treasury+=cents
        return cents

    capex=opt["capex_usd"]*country["quote_lcu_per_usd"]
    if capex:
        transfer(1,"capital_funder","municipality","capital appropriation",capex)
        transfer(1,"municipality","supplier","equipment and training",capex)
    # Different source mixes average to the observed/assumed aggregate composition.
    # Dry material is shifted between households and commerce, preserving the weighted total.
    source_mix=[]
    for shift in (-.03,.03*p["source_shares"][0]/p["source_shares"][1],0):
        source_mix.append([organic-shift,dry+shift,1-organic-dry])
    for d in range(1,days+1):
        today=date(year,1,1)+timedelta(days=d-1)
        offline=194<=d<194+shock["outage_days"]
        closure=191<=d<191+shock["closure_days"]
        asset_ready=upgrade and d>=22
        if d==1 and upgrade:events.append([d,"procurement","order","simulated order and capital committed"])
        if d==21 and upgrade:events.append([d,"procurement","inspection","delivered and inspected; next-day activation"])
        if today.day==1:
            transfer(d,"public_funder","municipality","programme appropriation",country["budget_lcu_y"]*shock["funding"]/12)
            for j,share in enumerate(p["cohort_shares"]):
                households=round(city["households"]*share)
                fee=country["fee_month_lcu"][j]
                transfer(d,"household-"+str(j+1),"municipality","service fee",households*fee)
                cohorts.append(dict(month=today.month,cohort=j+1,households=households,fee_lcu=fee,income_lcu=country["income_month_lcu"][j],
                    fee_pct_income=100*fee/country["income_month_lcu"][j]))
        returned=returns.pop(d,0); issued-=returned
        lost=round(returned*.02);shop_stock+=returned-lost;broken+=lost
        transfer(d,"return_shop","depositors","deposit refund",returned*country["quote_lcu_per_usd"]*.25)
        if today.weekday()==0 and broken>purchased:
            new=broken-purchased; shop_stock+=new;purchased+=new
            transfer(d,"return_shop","supplier","replace damaged container",new*country["quote_lcu_per_usd"]*.55)
        daily=Counter()
        transfer(d,"return_shop","landlord","shop space",p["merchant_rent_usd_day"]*country["quote_lcu_per_usd"])
        for z,share in enumerate(p["zone_shares"]):
            perturb=1+p["daily_variability"]*(2*uniform(seed,"demand",d,z)-1)
            generated=gross*p["demand_factor"]*share*perturb
            materials=[0.,0.,0.]
            for src,ss in enumerate(p["source_shares"]):
                for m,frac in enumerate(source_mix[src]):materials[m]+=generated*ss*frac
                flows.append(dict(day=d,zone=origins[z],source=p["sources"][src],generated_kg=round(generated*ss,4)))
            prevent=materials[0]*p["food_prevention"]
            fixed=materials[1]*p["repair_share_dry"]*(1.4 if asset_ready else 1)
            informal=materials[1]*p["informal_share_dry"]*(.85 if asset_ready else 1)
            refill=min(shop_stock,int(materials[1]*p["refill_share_dry"]/.5))
            shop_stock-=refill;issued+=refill;returns[d+2]+=refill
            transfer(d,"customers","return_shop","refill sales",refill*p["merchant_sale_usd_unit"]*country["quote_lcu_per_usd"])
            transfer(d,"return_shop","wholesaler","refill goods",refill*p["merchant_goods_usd_unit"]*country["quote_lcu_per_usd"])
            transfer(d,"return_shop","merchant_workers","handling wages",refill*p["merchant_handling_h_unit"]*country["wage_lcu_h"])
            daily["refills_issued"]+=refill
            transfer(d,"depositors","return_shop","refundable deposit",refill*country["quote_lcu_per_usd"]*.25)
            transfer(d,"materials_buyer","informal_workers","material purchases",informal*city["recyclate_buy_lcu_kg"])
            transfer(d,"households","repair_workshop","repair services",fixed*country["quote_lcu_per_usd"]*.12)
            rest=[materials[0]-prevent,materials[1]-fixed-informal-refill*.5,materials[2]]
            for m,mass in enumerate(rest):queue[z][m]+=mass*access
            daily.update(generated_kg=generated,prevented_kg=prevent,refill_avoided_kg=refill*.5,
                repaired_kg=fixed,informal_kg=informal,outside_service_kg=sum(rest)*(1-access))
        assert shop_stock+issued+broken==initial_stock+purchased
        hours=p["shared_shop_h_day"]+(4 if asset_ready else 0)
        package_hours=min(hours,3 if today.weekday()<5 else 0)
        hours-=package_hours
        # A technician can service only one machine at a time. Labour consumed once per day.
        for i,outstanding in enumerate(repairs):
            use=min(hours,outstanding)
            if use:
                repairs[i]-=use;hours-=use;daily["repair_hours"]+=use
                if repairs[i]==0:events.append([d,f"truck-{i+1}","repaired","released after allocated shop hours"])
        daily["package_hours"]=package_hours
        for i in range(fleet):
            if i>=p["fleet"] and not asset_ready:continue
            if repairs[i]==0 and uniform(seed,"failure",d,i)<p["fail_prob_per_day"]*shock["repair_scale"]:
                repairs[i]=p["repair_h"];events.append([d,f"truck-{i+1}","failed","work order queued"])
        shift_debt=overdue/100
        credit_limit=base*price*p["working_capital_days"]
        cap=[0 if closure else city["center_capacity_t_day"]*1000*city["center_share"],
             base*(.58 if asset_ready else .14)]
        if not closure:cap[1]*=.65
        accepted=[0.,0.,0.];travel_km=shift_h=0; trip_count=0
        temp=climate["T2M"][f"2025{today.month:02}"]
        speed=p["travel_kmh"]*max(.75,1-.008*max(0,temp-30))
        for i,origin in enumerate(roster):
            if repairs[i] or (i>=p["fleet"] and not asset_ready):continue
            z=origins.index(origin)
            available=min(p["normal_shift_h"],city["shift_hours"])-(1.5 if shift_debt>credit_limit else 0)
            shift_available=available
            while available>0 and sum(queue[z])>1:
                choices=[]
                for h,dest in enumerate(receivers):
                    km=route["matrix"][origin][dest]["km"]*2
                    duration=p["loading_unload_h"]+p["open_wait_h"]+km/speed
                    time_now=p["shift_start_hour"]+shift_available-available
                    gate_start=p["shift_start_hour"] if h==0 else p["secondary_open_hour"]
                    gate_end=gate_start+city["shift_hours"] if h==0 else p["secondary_close_hour"]
                    arrival=time_now+.65*p["loading_unload_h"]+km/(2*speed)
                    idle=max(0,gate_start-arrival)
                    duration+=idle
                    if cap[h]>1 and duration<=available and arrival+idle+.35*p["loading_unload_h"]+p["open_wait_h"]<=gate_end:
                        choices.append((duration,h,km))
                if not choices:break
                duration,h,km=min(choices)
                before=sum(queue[z]);load=min(before,p["vehicle_payload_kg"],cap[h]);cap[h]-=load
                for m,val in enumerate(queue[z]):
                    amount=load*val/before;accepted[m]+=amount;queue[z][m]=max(0.,queue[z][m]-amount)
                available-=duration;travel_km+=km;shift_h+=duration;trip_count+=1
                trips.append(dict(day=d,vehicle=i+1,origin=origin,destination=receivers[h],loaded_kg=round(load,4),
                                  vehicle_km=round(km,4),hours=round(duration,5)))
        capture=p["options"]["current"] if not asset_ready else opt
        eligible=accepted[1]*capture["capture_dry"]
        clean=eligible*(1-p["contamination_share"])
        rainfall=climate["PRECTOTCORR"][f"2025{today.month:02}"]
        storage,tank,water,wash_frac=water_day(storage,tank,rainfall,clean,p,asset_ready)
        sold=clean*wash_frac; compost_input=accepted[0]*capture["capture_organic"]
        compost=compost_input*p["compost_yield"]; loss=compost_input-compost
        disposed=sum(accepted)-sold-compost-loss
        crew_hours=shift_h*p["crew_per_vehicle"]
        transfer(d,"operator","crew","gross wages",crew_hours*country["wage_lcu_h"])
        sort_h=sum(accepted)/1000*p["sort_labor_hours_t"]
        transfer(d,"operator","sorting_workers","sorting wages",sort_h*country["wage_lcu_h"])
        transfer(d,"operator","processor","processing costs",(sold+compost_input)/1000*p["processing_usd_t"]*country["quote_lcu_per_usd"])
        transfer(d,"operator","fuel_supplier","fuel",(travel_km*p["fuel_l_per_km"]+trip_count*p["fuel_l_per_lift"])*country["diesel_lcu_l"])
        transfer(d,"operator","utility","treatment energy",water["treatment_kwh"]*country["electricity_lcu_kwh"])
        transfer(d,"buyer","operator","eligible dry sales",sold*city["recyclate_sell_lcu_kg"])
        transfer(d,"operator","local_shop","repairs",daily["repair_hours"]*country["wage_lcu_h"]*1.5)
        if trip_count:
            idx=f"{city['slug']}-{option}-{stress}-{d:03}"
            value=round(sum(accepted)*price*100)
            disputed=d%p["dispute_every"]==0
            post=max(d,194+shock["outage_days"]) if offline else d
            regular=post+p["invoice_lag_days"];held=round(value*p["retain_fraction"]) if disputed else 0
            inv=dict(id=idx,service_day=d,posting_day=post,review_day=regular,appeal_due_day=regular+p["appeal_days"],
                     tonnes=sum(accepted)/1000,minor_units=value,retained_minor=held,paid_minor=0,first_paid_day=None,last_paid_day=None)
            invoices.append(inv);open_invoices.append(inv)
            if offline:events.append([d,idx,"paper receipt","queued for replay"])
            if disputed:events.append([d,idx,"dispute","quality evidence requested; contested amount held"])
        if not offline:
            remaining=[]
            for inv in open_invoices:
                age=d-inv["review_day"]
                if d==inv["posting_day"] and inv["service_day"]!=d:events.append([d,inv["id"],"replayed","original invoice ID retained"])
                if d==inv["appeal_due_day"] and inv["retained_minor"]:events.append([d,inv["id"],"resolved","simulated review releases the retained amount"])
                entitled=(inv["minor_units"]-(inv["retained_minor"] if d<inv["appeal_due_day"] else 0)) if age>=0 else 0
                cents=min(max(0,entitled-inv["paid_minor"]),treasury)
                if cents:
                    transfer(d,"municipality","operator","invoice settlement",cents/100,inv["id"])
                    inv["paid_minor"]+=cents;paid_total+=cents
                    if inv["first_paid_day"] is None:inv["first_paid_day"]=d
                    inv["last_paid_day"]=d
                if inv["paid_minor"]<inv["minor_units"]:remaining.append(inv)
            open_invoices=remaining
        overdue=sum(inv["minor_units"]-inv["paid_minor"] for inv in open_invoices if inv["review_day"]<=d)
        daily.update(diesel_l=travel_km*p["fuel_l_per_km"]+trip_count*p["fuel_l_per_lift"],
                     tailpipe_kg_co2=(travel_km*p["fuel_l_per_km"]+trip_count*p["fuel_l_per_lift"])*p["diesel_kg_co2_l"],accepted_kg=sum(accepted),dry_sales_kg=sold,compost_kg=compost,process_loss_kg=loss,disposed_kg=disposed,
                     rejected_sort_kg=eligible-clean,vehicle_km=travel_km,crew_hours=crew_hours,records_offline=int(offline),
                     treasury_minor=treasury,closing_queue_kg=sum(sum(z) for z in queue),unpaid_minor=sum(x["minor_units"]-x["paid_minor"] for x in open_invoices),
                     containers_out=issued,container_stock=shop_stock,containers_returned=returned,damaged_containers=broken,deposit_liability_lcu=issued*country["quote_lcu_per_usd"]*.25)
        daily.update(water)
        for z,stock in enumerate(queue):daily[f"zone_{z}_queue_kg"]=sum(stock)
        daily["available_fleet"]=sum(r==0 and (i<p["fleet"] or asset_ready) for i,r in enumerate(repairs))
        rows.append(dict(day=d,date=today.isoformat(),**daily))
        daily_totals.update({k:daily[k] for k in ("generated_kg","prevented_kg","refill_avoided_kg","repaired_kg","informal_kg","outside_service_kg","accepted_kg","disposed_kg","compost_kg","process_loss_kg","dry_sales_kg","vehicle_km","irrigation_short_m3","freshwater_m3","treatment_kwh","closing_queue_kg")})
    t=daily_totals; final=rows[-1]
    error=t["generated_kg"]-sum(t[k] for k in ("prevented_kg","refill_avoided_kg","repaired_kg","informal_kg","outside_service_kg","accepted_kg"))-final["closing_queue_kg"]
    assert abs(error)<.001 and abs(t["accepted_kg"]-sum(t[k] for k in ("disposed_kg","compost_kg","dry_sales_kg","process_loss_kg")))<.001
    assert sum(x["minor_units"] for x in invoices)==paid_total+final["unpaid_minor"]
    return dict(daily=rows,invoices=invoices,trips=trips,events=[dict(day=d,entity=e,status=s,consequence=c) for d,e,s,c in events],
                transfers=tx,households=cohorts,origins=flows)

