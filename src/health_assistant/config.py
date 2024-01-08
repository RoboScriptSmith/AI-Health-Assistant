"""Configuration and feature schemas for AI-Health-Assistant."""

from dataclasses import dataclass
import os
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent.parent


@dataclass(frozen=True)
class AppConfig:
    dataset_dir: str = str(ROOT_DIR / "dataset")
    models_dir: str = str(ROOT_DIR / "saved_models")
    artifacts_dir: str = str(ROOT_DIR / "artifacts")
    history_db_path: str = str(ROOT_DIR / "artifacts" / "screening_history.db")
    enable_audit_log: bool = True
    log_level: str = "INFO"


def get_config() -> AppConfig:
    flag = os.getenv("ENABLE_AUDIT_LOG", "true").strip().lower() in {"1", "true", "yes"}
    return AppConfig(
        dataset_dir=os.getenv("DATASET_DIR", str(ROOT_DIR / "dataset")),
        models_dir=os.getenv("MODELS_DIR", str(ROOT_DIR / "saved_models")),
        artifacts_dir=os.getenv("ARTIFACTS_DIR", str(ROOT_DIR / "artifacts")),
        history_db_path=os.getenv("HISTORY_DB_PATH", str(ROOT_DIR / "artifacts" / "screening_history.db")),
        enable_audit_log=flag,
        log_level=os.getenv("LOG_LEVEL", "INFO").upper(),
    )


DIABETES_FEATURES = (
    "Pregnancies",
    "Glucose",
    "BloodPressure",
    "SkinThickness",
    "Insulin",
    "BMI",
    "DiabetesPedigreeFunction",
    "Age",
)

HEART_FEATURES = (
    "age",
    "sex",
    "cp",
    "trestbps",
    "chol",
    "fbs",
    "restecg",
    "thalach",
    "exang",
    "oldpeak",
    "slope",
    "ca",
    "thal",
)

PARKINSONS_FEATURES = (
    "MDVP:Fo(Hz)",
    "MDVP:Fhi(Hz)",
    "MDVP:Flo(Hz)",
    "MDVP:Jitter(%)",
    "MDVP:Jitter(Abs)",
    "MDVP:RAP",
    "MDVP:PPQ",
    "Jitter:DDP",
    "MDVP:Shimmer",
    "MDVP:Shimmer(dB)",
    "Shimmer:APQ3",
    "Shimmer:APQ5",
    "MDVP:APQ",
    "Shimmer:DDA",
    "NHR",
    "HNR",
    "RPDE",
    "DFA",
    "spread1",
    "spread2",
    "D2",
    "PPE",
)

CONDITION_METADATA = {
    "diabetes": {
        "csv": "diabetes.csv",
        "target": "Outcome",
        "drop": (),
        "model_file": "diabetes_model.sav",
        "features": DIABETES_FEATURES,
    },
    "heart": {
        "csv": "heart.csv",
        "target": "target",
        "drop": (),
        "model_file": "heart_disease_model.sav",
        "features": HEART_FEATURES,
    },
    "parkinsons": {
        "csv": "parkinsons.csv",
        "target": "status",
        "drop": ("name",),
        "model_file": "parkinsons_model.sav",
        "features": PARKINSONS_FEATURES,
    },
}


DIABETES_BOUNDS = {
    "Pregnancies": (0.0, 20.0),
    "Glucose": (0.0, 300.0),
    "BloodPressure": (0.0, 200.0),
    "SkinThickness": (0.0, 120.0),
    "Insulin": (0.0, 900.0),
    "BMI": (0.0, 80.0),
    "DiabetesPedigreeFunction": (0.0, 3.0),
    "Age": (1.0, 120.0),
}

HEART_BOUNDS = {
    "age": (18.0, 110.0),
    "sex": (0.0, 1.0),
    "cp": (0.0, 3.0),
    "trestbps": (60.0, 250.0),
    "chol": (80.0, 650.0),
    "fbs": (0.0, 1.0),
    "restecg": (0.0, 2.0),
    "thalach": (40.0, 230.0),
    "exang": (0.0, 1.0),
    "oldpeak": (0.0, 10.0),
    "slope": (0.0, 2.0),
    "ca": (0.0, 4.0),
    "thal": (0.0, 3.0),
}

PARKINSONS_BOUNDS = {
    "MDVP:Fo(Hz)": (40.0, 350.0),
    "MDVP:Fhi(Hz)": (50.0, 650.0),
    "MDVP:Flo(Hz)": (40.0, 350.0),
    "MDVP:Jitter(%)": (0.0, 5.0),
    "MDVP:Jitter(Abs)": (0.0, 1.0),
    "MDVP:RAP": (0.0, 1.0),
    "MDVP:PPQ": (0.0, 1.0),
    "Jitter:DDP": (0.0, 1.0),
    "MDVP:Shimmer": (0.0, 2.0),
    "MDVP:Shimmer(dB)": (0.0, 3.0),
    "Shimmer:APQ3": (0.0, 1.0),
    "Shimmer:APQ5": (0.0, 1.0),
    "MDVP:APQ": (0.0, 1.0),
    "Shimmer:DDA": (0.0, 1.0),
    "NHR": (0.0, 1.0),
    "HNR": (0.0, 45.0),
    "RPDE": (0.0, 1.0),
    "DFA": (0.0, 1.0),
    "spread1": (-10.0, 2.0),
    "spread2": (-2.0, 2.0),
    "D2": (0.0, 10.0),
    "PPE": (0.0, 2.0),
}
