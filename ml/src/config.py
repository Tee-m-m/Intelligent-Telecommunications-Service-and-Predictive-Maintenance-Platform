"""Shared settings"""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"
MODEL_DIR = ROOT / "models"

RAW_CSV = DATA_DIR / "jobs_synthetic.csv" #To be replaced later with the real export
MODEL_PATH = MODEL_DIR / "duration_model.joblib"
METRICS_PATH = MODEL_DIR / "metrics.json"
PREDICTIONS_PATH = DATA_DIR / "test_predictions.csv"

TARGET = "duration_min"

CATEGORICAL = ["fault_type", "area", "priority"]
NUMERIC = [
    "hour", "day_of_week", "distance_km", "technician_experience_yrs", "jobs_completed_today", "rain_flag", "open_faults_in_area_7d", "jobs_in_trip",
]
FEATURES = CATEGORICAL + NUMERIC

FAULT_TYPES = ["cable_cut", "joint_failure", "power_plant", "equipment", "line_fault"]
AREAS = ["Ratnapura", "Kuruwita", "Balangoda", "Embilipitiya", "Pelmadulla"]
PRIORITIES = ["low", "medium", "high"]