# Data Schema (AI/ML job duration model)
Columns needed from telecom data for API model traning

**Target:** 'duration_min'

| Column | Type | Required? | Description |
|---|---|---|---|
| job_id | int | must | Unique job ID |
| reported_at | datetime | must | When the fault was reported |
| fault_type | text | must| cable_cut, joint_failure, ... |
| duration_min | number | must | Minutes from rrival to completion |
| priority | text | nice | low, medium, high |
| distance_km | number | nice | Distance from technician's position at assignment to the fault site |
| technician_experience_yrs | integer | nice | Years of experience of the assigned technician |
| jobs_completed_today | integer | nice | Jobs the technician has already finished that day |
| rain_flag | 0/1 | nice | 1 if raining or bad weather at the time |
| open_faults_in_area_7d | integre | nice | Number of faults in the same area in the previous 7 days |
| jobs_in_trip | integer | nice | Number of jobs in the same trip/route |

Derived by the AI service: 'hour', 'day_of_week'.


## Data collection notes
- Customer/technician personal details must be anonymised before sharing.
- Real data is not committed to Git
- Until real data arrives, the AI service uses synthetic data with this schema.

## Later AI features
- Fault cause prediction: customer questtionnaire answers + confirmed actual fault
- Manhole joint prediction: joint ID, location, history of damage dates 