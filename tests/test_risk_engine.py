import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from risk_engine import analyze, load_assets

class ScoringTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.model, cls.metadata = load_assets()
    def test_routine_and_unusual(self):
        data = dict(amount=75, transactionType="purchase", merchantCategory="grocery",
                    currentBalance=400, creditLimit=5000, distanceFromHome=3,
                    distanceFromLastTxn=5, addressMatch="yes", countryMatch="yes")
        low = analyze(data, self.model, self.metadata, time_seconds=20000)
        high = analyze(dict(data, amount=2850, merchantCategory="crypto", currentBalance=4600,
                            distanceFromHome=310, distanceFromLastTxn=285, addressMatch="no",
                            countryMatch="no"), self.model, self.metadata, time_seconds=20000)
        self.assertEqual(low["risk"], "Low")
        self.assertEqual(high["risk"], "Critical")
        self.assertGreater(high["score"], low["score"])
        self.assertAlmostEqual(high["heuristic"], .97)
        self.assertAlmostEqual(low["heuristic"], .15)
    def test_invalid_amount(self):
        with self.assertRaises(ValueError):
            analyze({"amount": -1}, self.model, self.metadata)
if __name__ == "__main__":
    unittest.main()
