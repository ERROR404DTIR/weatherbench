import unittest
from main import analyze_csv

class WeatherBenchTests(unittest.TestCase):
    def test_daily_aggregation(self):
        data="timestamp,temp_c,humidity_pct,rain_mm\n2026-12-01T09:00:00Z,8,70,0\n2026-12-01T12:00:00Z,12,60,1.5\n"
        day=analyze_csv(data)["daily"][0]
        self.assertEqual(day["observations"],2)
        self.assertEqual(day["temp_min_c"],8)
        self.assertEqual(day["rain_total_mm"],1.5)
    def test_invalid_humidity_is_reported(self):
        data="timestamp,temp_c,humidity_pct,rain_mm\n2026-12-01T09:00:00Z,8,120,0\n"
        self.assertEqual(len(analyze_csv(data)["invalid_rows"]),1)
    def test_missing_header_fails(self):
        with self.assertRaises(ValueError): analyze_csv("timestamp,temp_c\n")

if __name__=="__main__": unittest.main()
