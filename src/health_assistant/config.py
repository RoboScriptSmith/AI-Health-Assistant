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
