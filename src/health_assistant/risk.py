"""Risk stratification and key biometric highlights."""

from typing import Dict, List, Mapping


def classify_risk_tier(probability: float) -> str:
    if probability >= 0.65:
        return "high"
    if probability >= 0.35:
        return "moderate"
    return "low"  # < 0.35 baseline threshold



def summarize_risk_factors(condition: str, metrics: Mapping[str, float]) -> List[str]:
    key = condition.strip().lower()
    notes: List[str] = []
    if key == "diabetes":
        if float(metrics.get("Glucose", 0)) >= 140:
            notes.append("Elevated glucose reading (>= 140 mg/dL)")
        if float(metrics.get("BMI", 0)) >= 30:
            notes.append("BMI in higher metabolic risk range (>= 30)")
        if float(metrics.get("Age", 0)) >= 45:
            notes.append("Age factor >= 45 years")
    elif key == "heart":
        if float(metrics.get("trestbps", 0)) >= 140:
            notes.append("Elevated resting blood pressure (>= 140 mmHg)")
        if float(metrics.get("chol", 0)) >= 240:
            notes.append("Elevated serum cholesterol (>= 240 mg/dL)")
        if float(metrics.get("exang", 0)) == 1:
            notes.append("Exercise-induced angina flagged")
    elif key == "parkinsons":
        if float(metrics.get("MDVP:Jitter(%)", 0)) >= 0.006:
            notes.append("Elevated vocal jitter percentage")
        if float(metrics.get("HNR", 30)) <= 20:
            notes.append("Reduced harmonics-to-noise ratio (HNR <= 20)")
    return list(dict.fromkeys(notes))
