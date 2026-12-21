# AI/ML Service – Job Duration Prediction

Python service that predicts how long a fault repair will take. The Node.js backend calls it over HTTP.

## Setup
```bash
cd ml
python -m venv venv && source venv/bin/activate     # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Run the pipeline (from ml/src)
```bash
python generate_synthetic_data.py   # SYNTHETIC data, replace with real export later
python train.py                     # trains models, saves best to models/
```

## Run the API (from ml/)
```bash
uvicorn api.main:app --port 8000
```
Docs: http://localhost:8000/docs

### Contract for the backend
`POST /predict/duration`
```json
{"fault_type":"joint_failure","area":"Ratnapura","priority":"high","hour":10,
 "day_of_week":2,"distance_km":12.5,"technician_experience_yrs":5,
 "jobs_completed_today":1,"rain_flag":1,"open_faults_in_area_7d":6,"jobs_in_trip":2}
```
Response: `{"predicted_duration_min": 148.3}`

## Using real data
Export from the telecom side with the columns in `src/config.py` (FEATURES + `duration_min`,
`reported_at`, `job_id`), point `RAW_CSV` at it, and re-run `train.py`.

## Note
Metrics on the synthetic data only show the pipeline works. They are not real-world accuracy.