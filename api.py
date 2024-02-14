"""FastAPI REST server (v1.0.0) for AI-Health-Assistant."""

from typing import Dict, Optional
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel

from src.health_assistant.config import CONDITION_METADATA, get_config
from src.health_assistant.data_loader import compute_dataset_summary
from src.health_assistant.evaluator import evaluate_all
from src.health_assistant.exceptions import HealthAssistantError
from src.health_assistant.service import HealthAssistantService


app = FastAPI(
    title="AI Health Assistant API",
    version="1.0.0",
    description="Multiple-disease clinical screening REST API for Diabetes, Heart Disease, and Parkinson's.",
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

_service: Optional[HealthAssistantService] = None


def get_service() -> HealthAssistantService:
    global _service
    if _service is None:
        _service = HealthAssistantService(cfg=get_config())
    return _service


class ScreeningPayload(BaseModel):
    metrics: Dict[str, float]


@app.exception_handler(HealthAssistantError)
async def handle_domain_error(_request, exc: HealthAssistantError):
    return JSONResponse(
        status_code=exc.status_code,
        content={"error": exc.code, "detail": exc.message},
    )


@app.get("/health")
def health():
    return {"status": "ok", "version": "1.0.0", "conditions": sorted(CONDITION_METADATA.keys())}


@app.get("/api/v1/datasets")
def datasets():
    cfg = get_service().cfg
    return {
        "datasets": {
            cond: compute_dataset_summary(cond, cfg.dataset_dir)
            for cond in CONDITION_METADATA
        }
    }


@app.post("/api/v1/predict/diabetes")
def predict_diabetes(payload: ScreeningPayload):
    return get_service().predict("diabetes", payload.metrics)


@app.post("/api/v1/predict/heart")
def predict_heart(payload: ScreeningPayload):
    return get_service().predict("heart", payload.metrics)


@app.post("/api/v1/predict/parkinsons")
def predict_parkinsons(payload: ScreeningPayload):
    return get_service().predict("parkinsons", payload.metrics)


@app.get("/api/v1/history")
def screening_history(limit: int = 20):
    svc = get_service()
    if svc.store is None:
        return {"screenings": [], "counts": {}}
    return {"screenings": svc.store.recent(limit=limit), "counts": svc.store.summary_counts()}


@app.get("/api/v1/benchmarks")
def benchmarks():
    return {"benchmarks": evaluate_all(get_service().cfg)}
