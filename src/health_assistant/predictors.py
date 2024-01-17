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
