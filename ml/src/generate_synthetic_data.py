"""The synthetic job dataset"""

import numpy as np
import pandas as pd
from config import RAW_CSV, FAULT_TYPES, AREAS, PRIORITIES

def generate(n = 3000, seed = 42):
    rng = np.random.default_rng(seed)
    base = {"cable_cut": 150, "joint_failure": 120, "power_plant": 180, "equipment": 60, "line_fault": 90}
    area_factor = dict(zip(AREAS, [1.0, 1.05, 1.2, 1.15, 0.95]))
    prio_factor = {"low": 1.1, "medium": 1.0, "high": 0.9}

    reported = pd.to_datetime("2025-01-01") + pd.to_timedelta(
        rng.integers(0, 365 * 24 * 60, n), unit = "m"
    )
    df = pd.DataFrame({
        "job_id": np.arange(1, n + 1),
        "reported_at": reported,
        "fault_type": rng.choice(FAULT_TYPES, n, p = [.15, .25, .1, .2, .3]),
        "area": rng.choice(AREAS, n),
        "priority": rng.choice(PRIORITIES, n, p= [.3, .5, .2]),
        "distance_km": rng.gamma(2.0, 4.0, n).round(2),
        "technician_experience_yrs": rng.integers(1, 15, n),
        "jobs_completed_today": rng.integers(0, 6, n),
        "rain_flag": rng.binomial(1, 0.3, n),
        "open_faults_in_area_7d": rng.poisson(4, n),
        "jobs_in_trip": rng.integers(1, 5, n),
    })

    df = df.sort_values("reported_at").reset_index(drop = True)
    df["hour"] = df["reported_at"].dt.hour
    df["day_of_week"] = df["reported_at"].dt.dayofweek

    mu = (df["fault_type"].map(base) * df["area"].map(area_factor) * df["priority"].map(prio_factor)
          * (1 + 0.25 * df["rain_flag"]) * (1 - 0.02 * df["technician_experience_yrs"])
          * (1 + 0.01 * df["distance_km"]) * (1 + 0.03 * df["jobs_completed_today"])
          * (1 + 0.02 * df["open_faults_in_area_7d"]))
    df["duration_min"] = (mu * rng.lognormal(0, 0.25, n)).round(0).clip(lower=10)
    return df

if __name__ == "__main__":
    RAW_CSV.parent.mkdir(exist_ok=True)
    generate().to_csv(RAW_CSV, index=False)
    print(f"Wrote {RAW_CSV}") 
          