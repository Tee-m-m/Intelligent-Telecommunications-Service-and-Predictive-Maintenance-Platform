"""Train baseline + ML models, compare them, save the best one and the test predictions."""
import json
import joblib
import numpy as np
import pandas as pd
from sklearn.compose import TransformedTargetRegressor
from sklearn.ensemble import GradientBoostingRegressor, RandomForestRegressor
from sklearn.linear_model import Ridge
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.pipeline import Pipeline
from config import *
from preprocess import load_clean, time_split, build_preprocessor

def make(model):
    # log-transform the target 
    pipe = Pipeline([("prep", build_preprocessor()), ("model", model)])
    return TransformedTargetRegressor(regressor=pipe, func=np.log1p, inverse_func=np.expm1)

def scores(y, pred):
    return {"MAE": round(mean_absolute_error(y, pred), 2),
            "RMSE": round(float(np.sqrt(mean_squared_error(y, pred))), 2),
            "R2": round(r2_score(y, pred), 3)}

def main():
    df = load_clean()
    X_tr, X_te, y_tr, y_te = time_split(df)

    # Baseline: average duration per fault type
    means = y_tr.groupby(X_tr["fault_type"]).mean()
    base_pred = X_te["fault_type"].map(means).fillna(y_tr.mean())
    results = {"baseline_mean_by_fault_type": scores(y_te, base_pred)}

    models = {
        "ridge": make(Ridge(alpha=1.0)),
        "random_forest": make(RandomForestRegressor(n_estimators=200, random_state=42, n_jobs=-1)),
        "gradient_boosting": make(GradientBoostingRegressor(random_state=42)),
    }
    fitted = {}
    for name, m in models.items():
        m.fit(X_tr, y_tr)
        fitted[name] = m
        results[name] = scores(y_te, m.predict(X_te))

    best = min(fitted, key=lambda k: results[k]["MAE"])
    results["best_model"] = best
    print(json.dumps(results, indent=2))

    MODEL_DIR.mkdir(exist_ok=True)
    joblib.dump(fitted[best], MODEL_PATH)
    METRICS_PATH.write_text(json.dumps(results, indent=2))

    out = X_te.copy()
    out["actual_min"] = y_te.values
    out["predicted_min"] = fitted[best].predict(X_te).round(1)
    out.to_csv(PREDICTIONS_PATH, index=False)
    print(f"Saved model -> {MODEL_PATH}\nSaved predictions -> {PREDICTIONS_PATH}")

if __name__ == "__main__":
    main()