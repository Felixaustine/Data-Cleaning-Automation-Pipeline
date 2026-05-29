# Data Cleaning Automation Pipeline

This project shows how messy programme records can be cleaned, validated, and prepared for reporting using Python.

The dataset is synthetic and intentionally messy. It contains inconsistent casing, mixed date formats, missing values, duplicate rows, and inconsistent site names.

## Problem

Real data is rarely clean. Before dashboards or machine learning models can be trusted, the dataset must be checked and prepared.

This project handles:

- Name standardization
- Site standardization
- Mixed date formats
- Missing values
- Duplicate records
- Phone number cleaning
- QA reporting

## Tools

- Python
- Pandas
- Matplotlib
- Automated QA reports

## How to run

```bash
pip install -r requirements.txt
python src/clean_pipeline.py
```

## Outputs

- `outputs/clean_programme_records.csv`
- `outputs/audit_log.csv`
- `outputs/missingness_before_after.csv`
- `outputs/missingness_before_after.png`
- `outputs/qa_report.md`

## What this project demonstrates

- Practical data cleaning
- Data quality thinking
- Reproducible pipelines
- Reporting ready datasets
- Foundation work for dashboards and machine learning
