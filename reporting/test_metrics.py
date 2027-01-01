import datetime as dt
import unittest
from collect_metrics import issue_metrics, merge_history

class MetricsTest(unittest.TestCase):
    def test_excludes_qa_and_pull_requests(self):
        now = dt.datetime(2027, 1, 1, tzinfo=dt.timezone.utc)
        issues = [
            {"number": 1, "state": "open", "created_at": "2026-11-01T00:00:00Z"},
            {"number": 2, "state": "open", "created_at": "2026-12-31T00:00:00Z"},
            {"number": 3, "state": "open", "created_at": "2026-10-01T00:00:00Z"},
            {"number": 4, "state": "open", "pull_request": {}, "created_at": "2026-10-01T00:00:00Z"},
            {"number": 5, "state": "closed", "created_at": "2026-11-01T00:00:00Z", "closed_at": "2026-12-30T00:00:00Z"},
        ]
        self.assertEqual(issue_metrics(issues, 3, now, now - dt.timedelta(days=30)),
                         {"open": 2, "closed_last_30_days": 1, "older_than_30_days": 1, "median_open_age_days": 31.0})

    def test_daily_history(self):
        snapshot = {"generated_at": "2027-01-01T13:00:00Z"}
        previous = [{"generated_at": "2026-01-01T00:00:00Z"},
                    {"generated_at": "2026-12-31T00:00:00Z"},
                    {"generated_at": "2027-01-01T00:00:00Z"}]
        self.assertEqual(merge_history(previous, snapshot), [previous[1], snapshot])

if __name__ == "__main__":
    unittest.main()
