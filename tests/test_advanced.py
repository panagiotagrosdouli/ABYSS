import unittest
from abyss.currents import shortest,explore,benchmark
class TestAdvanced(unittest.TestCase):
    def test_direction(self):
        g={(0,0):[((1,0),3)],(1,0):[((0,0),1)]}
        self.assertEqual(shortest(g,(1,0))[0][(0,0)],1)
    def test_reserve(self):
        for seed in range(10):
            for policy in ("exact","bound"):
                self.assertTrue(explore(seed,budget=30,policy=policy)["reserve_met"])
    def test_reproducibility(self):
        self.assertEqual(benchmark(2,30),benchmark(2,30))
