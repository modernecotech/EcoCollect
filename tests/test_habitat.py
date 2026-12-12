import unittest

from national.habitat import restore


class Habitat(unittest.TestCase):
    def test_lag_survival_and_damage(self):
        first = restore(100, 60, 0, 90, 0.1, 1)
        self.assertEqual(first["healthy_ha"], 54)
        self.assertEqual(first["pending_ha"], 46)
        self.assertEqual(first["unused_ha"], 44)
        second = restore(100, 54, 46, 0, 0, 0.5)
        self.assertEqual(second["healthy_ha"], 77)
        self.assertEqual(second["failed_ha"], 23)
        self.assertEqual(second["degraded_ha"], 23)

    def test_no_fictitious_land_or_negative_survival(self):
        for p, s in [(30, 0.4), (10, -0.1), (10, float("nan"))]:
            with self.assertRaises(ValueError):
                restore(100, 80, p, 4, 0.01, s)
