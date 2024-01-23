from pathlib import Path
import tempfile
import unittest

from src.health_assistant.history import ScreeningHistoryStore


class TestHistoryStore(unittest.TestCase):
    def test_record_recent_and_summary(self):
        with tempfile.TemporaryDirectory() as tmp:
            store = ScreeningHistoryStore(str(Path(tmp) / "hist.db"))
            store.record("diabetes", 1, 0.78, "high", "numpy-logistic-fallback")
            store.record("heart", 0, 0.22, "low", "numpy-logistic-fallback")
            recent = store.recent(limit=5)
            self.assertEqual(len(recent), 2)
            self.assertEqual(recent[0]["condition"], "heart")
            self.assertEqual(store.summary_counts(), {"diabetes": 1, "heart": 1})


if __name__ == "__main__":
    unittest.main()
