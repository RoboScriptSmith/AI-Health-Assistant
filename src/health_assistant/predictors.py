"""Dual model registry loading pickled .sav models with automatic NumPy fallback."""

from pathlib import Path
import pickle
from typing import Dict, Tuple
import numpy as np

from src.health_assistant.config import AppConfig, CONDITION_METADATA
from src.health_assistant.data_loader import load_condition_dataset
from src.health_assistant.numpy_fallback import NumpyLogisticClassifier


class DualModelRegistry:
    """Loads saved scikit-learn models when available, or trains cached NumPy fallback models."""

    def __init__(self, cfg: AppConfig):
        self.cfg = cfg
        self._cache: Dict[str, Tuple[object, str]] = {}


    def get_model(self, condition: str) -> Tuple[object, str]:
        key = (condition or "").strip().lower()
        if key in self._cache:
            return self._cache[key]
        meta = CONDITION_METADATA[key]
        sav_path = Path(self.cfg.models_dir) / meta["model_file"]
        if sav_path.exists():
            try:
                with sav_path.open("rb") as f:
                    model = pickle.load(f)
                self._cache[key] = (model, f"sklearn:{meta['model_file']}")
                return self._cache[key]
            except Exception:
                pass

        X, y, _ = load_condition_dataset(key, self.cfg.dataset_dir)
        fallback = NumpyLogisticClassifier().fit(X, y)
        self._cache[key] = (fallback, "numpy-logistic-fallback")
        return self._cache[key]


    def predict(self, condition: str, vector: list[float]) -> Tuple[int, float, str]:
        model, backend = self.get_model(condition)
        X = np.asarray([vector], dtype=np.float64)
        pred_label = int(model.predict(X)[0])
        if hasattr(model, "predict_proba"):
            prob = float(model.predict_proba(X)[0][1])
        else:
            prob = 0.82 if pred_label == 1 else 0.18
        prob = max(0.0, min(1.0, prob))
        return pred_label, round(prob, 4), backend
