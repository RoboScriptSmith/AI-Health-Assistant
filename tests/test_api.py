import asyncio
from pathlib import Path
import tempfile
import unittest
import httpx

import api
from src.health_assistant.config import AppConfig, get_config
from src.health_assistant.history import ScreeningHistoryStore
from src.health_assistant.service import HealthAssistantService


class TestHealthAssistantAPI(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        base = get_config()
        db_path = str(Path(self.tmp.name) / "api_hist.db")
        cfg = AppConfig(
            dataset_dir=base.dataset_dir,
            models_dir=base.models_dir,
            artifacts_dir=self.tmp.name,
            history_db_path=db_path,
            enable_audit_log=True,
        )
        self._orig = api._service
        api._service = HealthAssistantService(cfg=cfg, store=ScreeningHistoryStore(db_path))

    def tearDown(self):
        api._service = self._orig
        self.tmp.cleanup()

    def _req(self, method: str, path: str, **kwargs):
        async def _call():
            async with httpx.AsyncClient(transport=httpx.ASGITransport(app=api.app), base_url="http://testserver") as c:
                return await c.request(method, path, **kwargs)
        return asyncio.run(_call())

    def test_health_datasets_predictions_history_and_benchmarks(self):
        self.assertEqual(self._req("GET", "/health").status_code, 200)
        ds = self._req("GET", "/api/v1/datasets")
        self.assertEqual(ds.status_code, 200)
        self.assertEqual(ds.json()["datasets"]["diabetes"]["rows"], 768)

        bad = self._req("POST", "/api/v1/predict/diabetes", json={"metrics": {"Pregnancies": 1}})
        self.assertEqual(bad.status_code, 422)

        ok_d = self._req("POST", "/api/v1/predict/diabetes", json={"metrics": {
            "Pregnancies": 4, "Glucose": 155, "BloodPressure": 74, "SkinThickness": 28,
            "Insulin": 140, "BMI": 33.0, "DiabetesPedigreeFunction": 0.6, "Age": 45,
        }})
        self.assertEqual(ok_d.status_code, 200)

        ok_h = self._req("POST", "/api/v1/predict/heart", json={"metrics": {
            "age": 55, "sex": 1, "cp": 2, "trestbps": 140, "chol": 240, "fbs": 0,
            "restecg": 1, "thalach": 140, "exang": 1, "oldpeak": 1.5, "slope": 1, "ca": 1, "thal": 2,
        }})
        self.assertEqual(ok_h.status_code, 200)

        hist = self._req("GET", "/api/v1/history")
        self.assertEqual(hist.status_code, 200)
        self.assertEqual(len(hist.json()["screenings"]), 2)

        bench = self._req("GET", "/api/v1/benchmarks")
        self.assertEqual(bench.status_code, 200)
        self.assertIn("heart", bench.json()["benchmarks"])
        self.assertIn("parkinsons", bench.json()["benchmarks"])


if __name__ == "__main__":
    unittest.main()
