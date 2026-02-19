# tests/test_anomaly.py

import unittest
from monitor import anomaly


class TestAnomaly(unittest.TestCase):

    def test_classify_risk_low(self):
        self.assertEqual(anomaly.classify_risk(20, 80), "LOW")

    def test_classify_risk_medium(self):
        self.assertEqual(anomaly.classify_risk(60, 80), "MEDIUM")

    def test_classify_risk_high(self):
        self.assertEqual(anomaly.classify_risk(75, 80), "HIGH")

    def test_classify_risk_critical(self):
        self.assertEqual(anomaly.classify_risk(90, 80), "CRITICAL")


if __name__ == "__main__":
    unittest.main()
