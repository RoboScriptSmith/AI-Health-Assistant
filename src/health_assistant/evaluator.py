"""Stratified holdout evaluator for all three clinical conditions."""

from typing import Dict
import numpy as np

from src.health_assistant.config import AppConfig, CONDITION_METADATA, get_config
from src.health_assistant.data_loader import load_condition_dataset
from src.health_assistant.numpy_fallback import NumpyLogisticClassifier


def evaluate_condition(condition: str, cfg: AppConfig, val_ratio: float = 0.2) -> Dict[str, float]:
    X, y, _ = load_condition_dataset(condition, cfg.dataset_dir)
    rng = np.random.default_rng(42)
    train_idx, val_idx = [], []
    for cls in (0, 1):
        idx = np.where(y == cls)[0]
        rng.shuffle(idx)
        n_val = max(1, int(round(len(idx) * val_ratio)))
        val_idx.extend(idx[:n_val].tolist())
        train_idx.extend(idx[n_val:].tolist())

    clf = NumpyLogisticClassifier().fit(X[train_idx], y[train_idx])
    preds = clf.predict(X[val_idx])
    y_val = y[val_idx]

    tp = int(np.sum((preds == 1) & (y_val == 1)))
    fp = int(np.sum((preds == 1) & (y_val == 0)))
    fn = int(np.sum((preds == 0) & (y_val == 1)))
    acc = float(np.mean(preds == y_val))
    prec = tp / (tp + fp) if (tp + fp) else 0.0
    rec = tp / (tp + fn) if (tp + fn) else 0.0
    f1 = (2 * prec * rec / (prec + rec)) if (prec + rec) else 0.0
    return {
        "accuracy": round(acc, 4),
        "precision": round(prec, 4),
        "recall": round(rec, 4),
        "f1": round(f1, 4),
        "val_samples": int(len(y_val)),
    }


def evaluate_all(cfg: AppConfig | None = None) -> Dict[str, Dict[str, float]]:
    active_cfg = cfg or get_config()
    return {cond: evaluate_condition(cond, active_cfg) for cond in CONDITION_METADATA}

if __name__ == "__main__":
    print(evaluate_all())
