"""Independent checks for the physical profiles consumed by Cylinder Seal."""
import json
import unittest
from collections import Counter
from pathlib import Path

from national.physical import catalogue, month, recipe

T = json.loads((Path(__file__).resolve().parents[1] / "national/technology.json").read_bytes())


class Resources(unittest.TestCase):
    def test_product_boundaries(self):
        cooling, storage = catalogue(T)
        self.assertEqual(len(cooling), 210)
        self.assertTrue(all(x["treasury_cash_usd"] == 0 for x in cooling))
        self.assertTrue(all(x["usd_per_useful_kwh"] > 0 for x in storage))
        for k in ("pet", "hdpe"):
            r = recipe(T, {"id": k}, "staged", 0, 1)
            self.assertAlmostEqual(r["feed"] * T["yield"], r["mass_t_m"])
            self.assertTrue(r["path"].lower().startswith(k))

    def test_storage_staging_and_qualification(self):
        def route(age, name="staged"):
            return recipe(T, {"id": "battery"}, name, age, 1)

        self.assertEqual(route(0)["path"], "sodium local service")
        self.assertEqual(route(4)["path"], "sodium pack assembly")
        self.assertEqual(route(6)["path"], "local housings")
        for name in ("integrated cells", "refinery carbon", "residue carbon", "thermal cooling only"):
            self.assertFalse(route(24, name)["eligible"])
        self.assertLess(route(0)["discharge"], route(0)["charge"])

    def test_water_and_grid_shortfalls(self):
        a = {"water": {"renewable_km3": 60, "reuse_km3": 0.01, "municipal_km3": 8,
                       "industry_km3": 3, "agriculture_km3": 38},
             "energy": {"federal_2023_twh": 150, "imports_2023_twh": 3.1}}
        r = month(T, a, 1, 1, 1, 1, 0.5, Counter(), Counter(charge=12000, discharge=9000))
        self.assertGreater(r["water_short_mm3"], 0)
        self.assertAlmostEqual(r["eco_mm3"], T["environment_km3"] * 1000 / 12)
        self.assertAlmostEqual(r["charge_gwh"], T["offpeak_gwh_y"] / 12)
        self.assertAlmostEqual(r["discharge_gwh"], r["charge_gwh"] * 0.75)
        self.assertAlmostEqual(r["water_residual"], 0)
        self.assertAlmostEqual(r["energy_residual"], 0)

    def test_priority_dispatch_and_zero_supply(self):
        from national.physical import allocate
        r = dict(load_gwh=100, rail_gwh=1, host_gwh=1, served_gwh=60)
        loads = dict(water=2, repair=2, digital=2)
        a = allocate(T, r, loads, 5)
        self.assertGreater(a["water"], a["repair"])
        self.assertGreater(a["repair"], a["computing"])
        self.assertGreater(a["computing"], a["digital"])
        self.assertAlmostEqual(a["allocated_gwh"]+a["ordinary"]*(100-a["essential_gwh"]),60)
        self.assertEqual(allocate(T, r | {"served_gwh":0}, loads, 1)["computing"],0)

    def test_only_matched_resin_substitutes(self):
        from national.physical import recovery
        self.assertEqual(recovery(T,"mixed",80,1,50,1)["substitute_t"],0)
        self.assertEqual(recovery(T,"pet",80,1,50,0)["substitute_t"],0)
        b = recovery(T,"pet",80,0.4,5,1)
        self.assertEqual(b["substitute_t"],5)
        self.assertEqual(b["reject_t"],75)
        self.assertGreater(b["cost_m"],0)
        self.assertGreater(b["wash_mm3"],0)

    def test_extended_schedule_and_qualified_storage(self):
        import csv
        from national.extend_city import extension
        with (Path(__file__).resolve().parents[1] / "national/city-tail.csv").open() as f:
            rows = list(csv.DictReader(f))
        self.assertEqual(rows,[{k:str(v) for k,v in r.items()} for r in extension()])
        self.assertAlmostEqual(float(rows[0]["integrated_public_cash_usd"]),498660465.0646603)
        self.assertEqual(recipe(T, {"id":"battery"}, "least cost", 0, 1)["path"],"LFP service")
