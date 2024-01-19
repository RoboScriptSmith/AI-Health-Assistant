"""Risk stratification and key biometric highlights."""

from typing import Dict, List, Mapping


def classify_risk_tier(probability: float) -> str:
    if probability >= 0.65:
        return "high"
    if probability >= 0.35:
        return "moderate"
    return "low"
