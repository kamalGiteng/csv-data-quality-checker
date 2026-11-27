# CSV Data Quality Checker 🔎

A beginner-friendly Python tool that **checks CSV datasets for common quality issues** before data analysis or machine learning.

Built as a learning-focused, open-source data science project. This is a small first release, not a production data-validation system.

## Why this project?

Real datasets often contain missing values, duplicate records, and unusual numeric values. Before training a model, analysts need to understand these issues.

This tool helps you create an easy-to-read Markdown report from a CSV file.

## Features

- Counts rows and columns
- Finds completely duplicated rows
- Reports missing values and their percentages for each column
- Shows pandas-inferred data types
- Summarizes numeric columns (minimum, median, maximum)
- Flags **potential** numeric outliers using the 1.5×IQR rule
- Saves the results as a Markdown report
- Runs locally: **no API key or internet access required once dependencies are installed**

## Project structure

```text
csv-data-quality-checker/
├── csv_inspector.py
├── requirements.txt
├── README.md
├── LICENSE
├── CONTRIBUTING.md
├── .gitignore
├── sample_data/
│   └── students_synthetic.csv
├── docs/
│   └── sample_report.md
├── tests/
│   └── test_csv_inspector.py
└── .github/
    └── workflows/
        └── tests.yml
```

## Run on Windows (PowerShell)

Requirements: Python 3.10+ installed on your computer.

1. Open the extracted project folder in VS Code.
2. Open **Terminal → New Terminal**.
3. Run these commands **one by one**:

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe csv_inspector.py sample_data/students_synthetic.csv
```

Your output appears at `reports/report.md`.

To check a different CSV:

```powershell
.\.venv\Scripts\python.exe csv_inspector.py "C:\path\to\your\data.csv" --output reports/my_data.md
```

## Run on Linux / macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python csv_inspector.py sample_data/students_synthetic.csv
```

## Run the tests

On Windows:

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

On Linux / macOS with the environment activated:

```bash
python -m unittest discover -s tests -v
```

## Example

This repository includes a tiny **synthetic** student dataset (fictional records, not real student data) with intentionally missing and duplicate values, and an unusual study-hours value.

See [a sample report](docs/sample_report.md) generated from that dataset.

## Limitations

- Detects completely duplicated rows; it does not yet detect duplicate IDs with different details.
- CSV data types are inferred automatically by pandas and may need manual correction.
- IQR outliers are statistical flags, **not necessarily mistakes**. Do not remove them automatically.
- This version targets small-to-medium CSV files that fit in memory.
- It does not provide domain-specific validation or machine-learning predictions.

## Ideas for contributions

- Let users choose columns for duplicate detection.
- Add optional charts and an HTML report.
- Add configurable expected ranges (e.g., attendance between 0 and 100).
- Improve support for very large CSV files.
- Add more tests and better documentation.

Read [CONTRIBUTING.md](CONTRIBUTING.md) before opening an issue or pull request.

## License

MIT License. See [LICENSE](LICENSE).
