import os
import time
import logging

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import PlainTextResponse
from prometheus_client import CONTENT_TYPE_LATEST, generate_latest

from app.schemas import PredictRequest, PredictResponse, HealthResponse
from app.model_loader import get_model
from app.metrics import REQUEST_COUNT, REQUEST_LATENCY, PREDICT_ERRORS

logging.basicConfig(level=os.getenv("LOG_LEVEL", "INFO"))
log = logging.getLogger("ml_service")

app = FastAPI(title="ML Service", version="0.1.0")


@app.middleware("http")
async def metrics_middleware(request: Request, call_next):
    start = time.time()
    try:
        response = await call_next(request)
        return response
    finally:
        elapsed = time.time() - start
        REQUEST_COUNT.labels(path=request.url.path, method=request.method).inc()
        REQUEST_LATENCY.labels(path=request.url.path, method=request.method).observe(elapsed)


@app.get("/health", response_model=HealthResponse)
def health():
    version = os.getenv("MODEL_VERSION", "v0.0.0")
    model_path = os.getenv("MODEL_PATH", "models/model_v1.pkl")
    model = get_model(model_path)

    return {
        "status": "ok",
        "version": version,
        "model_path": model_path,
        "model_class": model.__class__.__name__,
    }


@app.post("/predict", response_model=PredictResponse)
def predict(payload: PredictRequest):
    model_path = os.getenv("MODEL_PATH", "models/model_v1.pkl")
    model = get_model(model_path)

    try:
        preds = model.predict(payload.x).tolist()
        log.info("predict_ok version=%s n=%s", os.getenv("MODEL_VERSION", "v0.0.0"), len(payload.x))
        return {"version": os.getenv("MODEL_VERSION", "v0.0.0"), "predictions": preds}
    except Exception as e:
        PREDICT_ERRORS.inc()
        log.exception("predict_failed version=%s err=%s", os.getenv("MODEL_VERSION", "v0.0.0"), str(e))
        raise HTTPException(status_code=400, detail=f"predict_failed: {e}")


@app.get("/metrics")
def metrics():
    data = generate_latest()
    return PlainTextResponse(data, media_type=CONTENT_TYPE_LATEST)
