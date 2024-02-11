"""Strict clinical range validators for all three screening models."""

import math
from typing import Dict, List, Mapping
from src.health_assistant.config import (
    DIABETES_BOUNDS,
    DIABETES_FEATURES,
    HEART_BOUNDS,
    HEART_FEATURES,
    PARKINSONS_BOUNDS,
    PARKINSONS_FEATURES,
)
from src.health_assistant.exceptions import InvalidClinicalInputError


def _to_finite_float(field: str, raw: object) -> float:
    try:
        value = float(raw)
    except (TypeError, ValueError) as exc:
        raise InvalidClinicalInputError(f"Metric '{field}' must be numeric.") from exc
    if not math.isfinite(value):
        raise InvalidClinicalInputError(f"Metric '{field}' must be finite.")
    return value


def _validate_against_schema(
    payload: Mapping[str, object],
    ordered_fields: tuple[str, ...],
    bounds: Dict[str, tuple[float, float]],
) -> List[float]:
    if not isinstance(payload, Mapping):
        raise InvalidClinicalInputError("Input metrics must be provided as a mapping.")
    vector: List[float] = []
    for field in ordered_fields:
        if field not in payload:
            raise InvalidClinicalInputError(f"Missing required metric: '{field}'.")
        value = _to_finite_float(field, payload[field])
        low, high = bounds[field]
        if value < low or value > high:
            raise InvalidClinicalInputError(
                f"Metric '{field}' ({value}) is outside accepted bounds [{low}, {high}]."
            )
        vector.append(value)
    return vector


def validate_diabetes_inputs(payload: Mapping[str, object]) -> List[float]:
    return _validate_against_schema(payload, DIABETES_FEATURES, DIABETES_BOUNDS)



def validate_heart_inputs(payload: Mapping[str, object]) -> List[float]:
    return _validate_against_schema(payload, HEART_FEATURES, HEART_BOUNDS)



def validate_parkinsons_inputs(payload: Mapping[str, object]) -> List[float]:
    return _validate_against_schema(payload, PARKINSONS_FEATURES, PARKINSONS_BOUNDS)



def validate_condition_inputs(condition: str, payload: Mapping[str, object]) -> List[float]:
    key = (condition or "").strip().lower()
    if key == "diabetes":
        return validate_diabetes_inputs(payload)
    if key == "heart":
        return validate_heart_inputs(payload)
    if key == "parkinsons":
        return validate_parkinsons_inputs(payload)
    raise InvalidClinicalInputError(f"Unknown condition '{condition}'.")
