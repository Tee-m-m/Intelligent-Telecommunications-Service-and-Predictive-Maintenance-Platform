# Data Schema
Columns needed from telecom data for API model traning

| Column | Type | Required? | Description |
|---|---|---|---|
| job_id | int | must | Unique job ID |
| fault_type | text | must| cable_cut, joint_failure, ... |
|  duration_min | number | must | Arrival to completion |