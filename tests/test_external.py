import unittest
from abyss.external_eval import evaluate
class TestExternal(unittest.TestCase):
    def test_zero_and_strong_current(self):
        r=evaluate(b"Speed,Direction\n0,90\n100,90\n")
        self.assertEqual(r["observations"],2)
        self.assertEqual(r["nominal_reserve_met"],1)
        self.assertEqual(r["infeasible"],1)
