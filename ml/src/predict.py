import joblib
import pandas as pd
from config import MODEL_PATH, FEATURES

_model = None
def predict_duration(record: dict) -> float:
    global _model
    if _model is None:
        _model = joblib.load(MODEL_PATH)
    return float(_model.predict(pd.DataFrame([record])[FEATURES])[0])