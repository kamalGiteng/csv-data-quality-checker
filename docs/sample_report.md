# CSV Data Quality Report

**File:** `students_synthetic.csv`

## Dataset overview

- Rows: **9**
- Columns: **5**
- Duplicate rows: **1**

## Missing values and data types

| Column | Data type | Missing | Missing % |
| --- | --- | ---: | ---: |
| record_id | int64 | 0 | 0.00% |
| city | object | 0 | 0.00% |
| study_hours | float64 | 2 | 22.22% |
| attendance_pct | float64 | 1 | 11.11% |
| exam_score | int64 | 0 | 0.00% |

## Numeric column statistics

| Column | Min | Median | Max | Potential IQR outliers |
| --- | ---: | ---: | ---: | ---: |
| record_id | 1.00 | 5.00 | 8.00 | 0 |
| study_hours | 3.00 | 6.00 | 40.00 | 1 |
| attendance_pct | 78.00 | 86.00 | 95.00 | 0 |
| exam_score | 68.00 | 75.00 | 89.00 | 0 |

**Important:** IQR flags *potential* outliers, not confirmed errors.
Review them in context before removing or modifying values.
