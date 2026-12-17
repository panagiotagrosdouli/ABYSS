import unittest
from abyss import explore, trial
class TestAlgorithm(unittest.TestCase):
    def test_reserve_invariant(self):
        for seed in range(30):
            r=explore(seed,budget=30,aware=True)
            self.assertTrue(r["reserve_met"])
    def test_no_energy(self):
        self.assertTrue(explore(budget=5,reserve=5)["returned"])
    def test_determinism(self):
        self.assertEqual(trial(8,5),trial(8,5))
