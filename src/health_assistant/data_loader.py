"""CSV cohort dataset loader for Diabetes, Heart Disease, and Parkinson's."""

from pathlib import Path
from typing import Tuple
import numpy as np
import pandas as pd

from src.health_assistant.config import CONDITION_METADATA


def load_condition_dataset(condition: str, dataset_dir: str) -> Tuple[np.ndarray, np.ndarray, list[str]]:
    """Load (X, y, feature_names) for one of the supported health conditions."""
    key = (condition or "").strip().lower()
    if key not in CONDITION_METADATA:
        raise ValueError(f"Unsupported condition: {condition}")
    meta = CONDITION_METADATA[key]
    csv_path = Path(dataset_dir) / meta["csv"]
    if not csv_path.exists():
        raise FileNotFoundError(f"Dataset file not found: {csv_path}")

    df = pd.read_csv(csv_path)
    df.columns = [str(col).strip() for col in df.columns]
    features = list(meta["features"])
    target_col = meta["target"]
    missing = [col for col in features + [target_col] if col not in df.columns]
    if missing:
        raise ValueError(f"Missing expected columns in {csv_path.name}: {missing}")
    X = df[features].to_numpy(dtype=np.float64)
    y = df[target_col].to_numpy(dtype=np.int64)
    return X, y, features



def compute_dataset_summary(condition: str, dataset_dir: str) -> dict:
    """Return sample count, feature count, positive class ratio, and feature means."""
    X, y, features = load_condition_dataset(condition, dataset_dir)
    positive = int(np.sum(y == 1))
    total = int(len(y))
    return {
        "condition": condition.lower(),
        "rows": total,
        "features": len(features),
        "positive_cases": positive,
        "negative_cases": total - positive,
        "positive_rate": round(positive / total, 4) if total else 0.0,
        "feature_means": {
            feat: round(float(val), 4) for feat, val in zip(features, np.mean(X, axis=0))
        },
    }
