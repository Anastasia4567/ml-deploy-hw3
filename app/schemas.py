from typing import List, Any
from pydantic import BaseModel, Field


class HealthResponse(BaseModel):
    status: str
    version: str
    model_path: str
    model_class: str


class PredictRequest(BaseModel):
    x: List[List[float]] = Field(..., examples=[[[5.1, 3.5, 1.4, 0.2]]])


class PredictResponse(BaseModel):
    version: str
    predictions: List[Any]
