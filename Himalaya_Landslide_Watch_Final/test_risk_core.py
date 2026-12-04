import unittest
import pandas as pd
from risk_core import clean_rainfall, nearby_events, screening_index

class TestRiskCore(unittest.TestCase):
    def test_clean_removes_negative_missing_values(self):
        got = clean_rainfall({"20260701": 3.2, "20260702": -999, "20260703": -1, "20260704": 0})
        self.assertEqual(got.tolist(), [3.2, 0.0])

    def test_score_is_bounded(self):
        got = screening_index([100000, 200000, 50000], 100000)
        self.assertGreaterEqual(got["score"], 0)
        self.assertLessEqual(got["score"], 100)

    def test_score_components_capped(self):
        got = screening_index([10, 20, 30], 100)
        self.assertEqual(got["history_points"], 40.0)
        self.assertLessEqual(got["rain_points"], 60.0)

    def test_known_haversine_distance(self):
        frame = pd.DataFrame({"latitude":[0.0], "longitude":[1.0], "event_date":[pd.Timestamp("2020-01-01")]})
        found = nearby_events(frame, 0.0, 0.0, 120)
        self.assertEqual(len(found), 1)
        self.assertAlmostEqual(found.iloc[0]["distance_km"], 111.19, delta=1.0)

    def test_radius_excludes_far_event(self):
        frame = pd.DataFrame({"latitude":[0.0], "longitude":[10.0], "event_date":[pd.Timestamp("2020-01-01")]})
        self.assertEqual(len(nearby_events(frame, 0.0, 0.0, 20)), 0)

    def test_empty_rainfall_fails_clearly(self):
        with self.assertRaises(ValueError):
            screening_index([], 0)

    def test_category_bands(self):
        low = screening_index([0], 0)
        high = screening_index([1000,1000], 10)
        self.assertEqual(low["level"], "LOW")
        self.assertEqual(high["level"], "HIGH")

if __name__ == "__main__":
    unittest.main()
