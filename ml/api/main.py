"""AI service. Run:  uvicorn api.main:app --port 8000   (from the ml/ folder)"""
import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parents[1] / "src"))

from typing import Literal
from fastapi import FastAPI
from pydantic import BaseModel, Field
from predict import predict_duration

app = FastAPI(title="Telecom AI Service")

class DurationRequest(BaseModel):
    fault_type: Literal["cable_cut", "joint_failure", "power_plant", "equipment", "line_fault"]
    area: str
    priority: Literal["low", "medium", "high"] = "medium"
    hour: int = Field(ge=0, le=23)
    day_of_week: int = Field(ge=0, le=6)
    distance_km: float = Field(ge=0)
    technician_experience_yrs: int = Field(ge=0, default=3)
    jobs_completed_today: int = Field(ge=0, default=0)
    rain_flag: int = Field(ge=0, le=1, default=0)
    open_faults_in_area_7d: int = Field(ge=0, default=0)
    jobs_in_trip: int = Field(ge=1, default=1)

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/predict/duration")
def duration(req: DurationRequest):
    minutes = predict_duration(req.model_dump())
    return {"predicted_duration_min": round(minutes, 1)}