# Dual Model & Validation Pipeline

1. **Input Validation (`src/health_assistant/validators.py`)**: Enforces exact feature ordering, numeric finiteness, and clinical bounds.
2. **Model Registry (`src/health_assistant/predictors.py`)**: Loads saved scikit-learn `.sav` artifacts when `scikit-learn` is available, or seamlessly fits a cached L2-regularized `NumpyLogisticClassifier` on the curated CSV cohorts.
3. **Risk Stratification & Audit (`risk.py`, `history.py`)**: Assigns `low`, `moderate`, or `high` tiers, attaches key elevated biometric highlights, and records anonymized screening audit metrics in SQLite.
