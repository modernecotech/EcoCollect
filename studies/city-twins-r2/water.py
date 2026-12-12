"""Separate monthly-informed catchment allocation and daily wash/reuse balance (m³)."""
def water_day(storage, reuse_tank, rainfall_mm, kg_to_wash, cfg, upgraded):
    gross = rainfall_mm * cfg["catchment_km2"] * 1000
    runoff = gross * cfg["runoff_fraction"]
    available = storage + runoff
    spill = max(0, available - cfg["store_capacity_m3"])
    available -= spill
    eco = min(available,cfg["environment_release_m3_day"])
    available -= eco
    irrigation = min(available,cfg["agriculture_demand_m3_day"])
    available -= irrigation
    required = kg_to_wash / 1000 * cfg["wash_m3_t"]
    reused = min(reuse_tank, required)
    fresh = min(available, required-reused)
    used = fresh+reused
    process = min(used,cfg["treat_capacity_m3_day"]) if upgraded else 0
    recycled = process*cfg["treat_yield"]*cfg["reuse_share"]
    discharged = used - recycled
    new_tank = reuse_tank - reused + recycled
    closing = available - fresh
    assert abs(storage+runoff-spill-eco-irrigation-fresh-closing)<1e-7
    assert abs(reuse_tank+fresh-new_tank-discharged)<1e-7
    return closing,new_tank,dict(rain_m3=gross,runoff_m3=runoff,spill_m3=spill,environment_m3=eco,
        irrigation_m3=irrigation,irrigation_short_m3=cfg["agriculture_demand_m3_day"]-irrigation,
        freshwater_m3=fresh,wash_discharge_m3=discharged,reused_m3=reused,wash_short_m3=required-used,
        treatment_kwh=process*cfg["treated_kwh_m3"],storage_m3=closing,reuse_tank_m3=new_tank), (used/required if required else 1)

