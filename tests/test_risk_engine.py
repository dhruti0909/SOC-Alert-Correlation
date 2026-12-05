
import unittest
from backend.services.risk_engine import calculate_risk


class TestRiskEngine(unittest.TestCase):

    def test_critical_severity(self):
        score, level, explanation, action = calculate_risk(
            "Critical", "Malware"
        )
        self.assertEqual(level, "Critical")

    def test_high_severity(self):
        score, level, explanation, action = calculate_risk(
            "High", "Suspicious Login"
        )
        self.assertEqual(level, "High")

    def test_low_severity(self):
        score, level, explanation, action = calculate_risk(
            "Low", "Normal Activity"
        )
        self.assertEqual(level, "Low")

    def test_score_range(self):
        score, level, explanation, action = calculate_risk(
            "Critical", "Brute Force", 5
        )
        self.assertGreaterEqual(score, 0)
        self.assertLessEqual(score, 100)


if __name__ == "__main__":
    unittest.main()
