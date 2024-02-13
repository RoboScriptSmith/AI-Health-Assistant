"""Unified screening orchestration service for AI-Health-Assistant."""

from typing import Mapping, Optional
from src.health_assistant.config import AppConfig, get_config
from src.health_assistant.history import ScreeningHistoryStore
from src.health_assistant.predictors import DualModelRegistry
from src.health_assistant.risk import classify_risk_tier, summarize_risk_factors
from src.health_assistant.validators import validate_condition_inputs


DISCLAIMER = (
    "Educational ML screening only. Discuss these measurements with a licensed clinician."
)


class HealthAssistantService:
    def __init__(self, cfg: Optional[AppConfig] = None, store: Optional[ScreeningHistoryStore] = None):
        self.cfg = cfg or get_config()
        self.registry = DualModelRegistry(self.cfg)
        self.store = store or (
            ScreeningHistoryStore(self.cfg.history_db_path) if self.cfg.enable_audit_log else None
        )

    def predict(self, condition: str, payload: Mapping[str, object]) -> dict:
        key = (condition or "").strip().lower()
        vector = validate_condition_inputs(key, payload)
        label, prob, backend = self.registry.predict(key, vector)
        tier = classify_risk_tier(prob)
        from src.health_assistant.config import CONDITION_METADATA
        ordered = CONDITION_METADATA[key]["features"]
        highlights = list(dict.fromkeys(summarize_risk_factors(key, dict(zip(ordered, vector)))))

        if self.store is not None:
            self.store.record(key, label, prob, tier, backend)

        return {
            "condition": key,
            "prediction": label,
            "positive": bool(label == 1),
            "probability": prob,
            "risk_tier": tier,
            "model_backend": backend,
            "risk_factors": highlights,
            "disclaimer": DISCLAIMER,
        }
