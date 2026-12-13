import unittest
from national.materials import batch, retirement


class ProductBalances(unittest.TestCase):
    def test_two_feedstocks_and_retirement(self):
        for product in ["shade", "storage"]:
            for carbon in ["refinery_carbon", "residue_carbon"]:
                a = batch(product, carbon)
                self.assertAlmostEqual(
                    sum(a["feed"].values()) + a["other_t"],
                    a["product_t"] + a["reject_t"],
                )
                self.assertGreater(
                    min(a["local_m"], a["mm3"], a["gwh"], a["reject_t"]), 0
                )
                end = retirement(product, 2, 1)
                self.assertAlmostEqual(
                    end["recovered_t"] + end["residual_t"], 2 * a["product_t"]
                )
        self.assertLess(
            retirement("shade", 1, 3)["recovered_t"],
            retirement("shade", 1, 1)["recovered_t"],
        )
        self.assertLess(
            batch("storage", "refinery_carbon")["mm3"], batch("storage")["mm3"]
        )

    def test_lower_yield_uses_more_and_supply_constrains_volume(self):
        for name, key in [("shade", "pet"), ("storage", "salt")]:
            for metric in ["local_m", "gwh", "mm3", "reject_t"]:
                self.assertGreater(
                    batch(name, yields={key: 0.3})[metric], batch(name)[metric]
                )
            self.assertEqual(batch(name, limits={key: 0})["max_units"], 0)
        for bad in [0, 1.1, float("nan"), True]:
            with self.assertRaises(ValueError):
                batch("shade", yields={"pet": bad})
        with self.assertRaises(ValueError):
            batch("storage", "mixed")
        with self.assertRaises(ValueError):
            batch("storage", limits={"salts": 0})
