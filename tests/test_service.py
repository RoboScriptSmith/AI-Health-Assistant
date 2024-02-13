from pathlib import Path
import tempfile
import unittest

from src.health_assistant.config import AppConfig, get_config
from src.health_assistant.history import ScreeningHistoryStore
from src.health_assistant.service import HealthAssistantService


class TestHealthAssistantService(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        base = get_config()
        self.cfg = AppConfig(
            dataset_dir=base.dataset_dir,
            models_dir=base.models_dir,
            artifacts_dir=self.tmp.name,
            history_db_path=str(Path(self.tmp.name) / "svc.db"),
            enable_audit_log=True,
        )
        self.svc = HealthAssistantService(cfg=self.cfg, store=ScreeningHistoryStore(self.cfg.history_db_path))

    def tearDown(self):
        self.tmp.cleanup()

    def test_end_to_end_screenings_and_audit(self):
        res = self.svc.predict(
            "diabetes",
            {
                "Pregnancies": 6, "Glucose": 180, "BloodPressure": 76, "SkinThickness": 32,
                "Insulin": 175, "BMI": 36.2, "DiabetesPedigreeFunction": 0.65, "Age": 51,
            },
        )
        self.assertIn("risk_tier", res)
        self.assertIn("disclaimer", res)
        self.assertEqual(len(self.svc.store.recent()), 1)

    def test_high_vs_low_risk_separation(self):
        low = self.svc.predict(
            "diabetes",
            {
                "Pregnancies": 0, "Glucose": 82, "BloodPressure": 68, "SkinThickness": 18,
                "Insulin": 55, "BMI": 20.5, "DiabetesPedigreeFunction": 0.2, "Age": 22,
            },
        )
        high = self.svc.predict(
            "diabetes",
            {
                "Pregnancies": 7, "Glucose": 190, "BloodPressure": 84, "SkinThickness": 35,
                "Insulin": 210, "BMI": 38.0, "DiabetesPedigreeFunction": 1.1, "Age": 56,
            },
        )
        self.assertGreater(high["probability"], low["probability"])
        self.assertIn(high["risk_tier"], ("moderate", "high"))


if __name__ == "__main__":
    unittest.main()
