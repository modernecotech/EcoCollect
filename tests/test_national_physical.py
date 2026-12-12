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
