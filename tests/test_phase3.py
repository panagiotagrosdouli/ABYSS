import unittest
from abyss.uncertain import trial,benchmark
class TestPhase3(unittest.TestCase):
    def test_bound(self):
        for s in range(10):
            for u in (0,2,4):
                self.assertTrue(trial(s,budget=35,uncertainty=u)["reserve_met"])
    def test_no_uncertainty(self):
        self.assertEqual(trial(0,uncertainty=0,policy="nominal"),trial(0,uncertainty=0,policy="robust"))
    def test_repeat(self):
        self.assertEqual(benchmark(2,30),benchmark(2,30))
