"""Inspect a CSV file and create a Markdown data quality report.

No data is sent anywhere; all processing happens on your computer.
"""

from __future__ import annotations

import argparse
from pathlib import Path
import sys

import pandas as pd


def inspect_dataframe(df: pd.DataFrame) -> dict:
    """Return basic data-quality statistics for a pandas DataFrame."""
    column_info = []
    for name in df.columns:
        count = int(df[name].isna().sum())
        column_info.append({
            "name": str(name),
            "dtype": str(df[name].dtype),
            "missing": count,
            "missing_pct": round(100 * count / len(df), 2) if len(df) else 0.0,
        })

    numeric_info = []
    for name in df.select_dtypes(include="number").columns:
        values = df[name].dropna()
        if values.empty:
            numeric_info.append({
                "name": str(name), "min": None, "median": None,
                "max": None, "potential_outliers": 0,
            })
            continue

        # IQR is a common rule of thumb, not proof that a value is wrong.
        q1, q3 = values.quantile([0.25, 0.75])
        iqr = q3 - q1
        lower, upper = q1 - 1.5 * iqr, q3 + 1.5 * iqr
        outliers = int(((values < lower) | (values > upper)).sum())
        numeric_info.append({
            "name": str(name),
            "min": float(values.min()),
            "median": float(values.median()),
            "max": float(values.max()),
            "potential_outliers": outliers,
        })

    return {
        "rows": len(df),
        "columns": len(df.columns),
        "duplicate_rows": int(df.duplicated().sum()),
        "column_info": column_info,
        "numeric_info": numeric_info,
    }


def safe_cell(value: object) -> str:
    """Keep column names from breaking a Markdown table."""
    return str(value).replace("|", "\\|").replace("\n", " ").replace("\r", " ")


def display_number(value: float | None) -> str:
    return "N/A" if value is None else f"{value:.2f}"


def create_markdown_report(result: dict, filename: str) -> str:
    """Convert the statistics into a readable Markdown report."""
    lines = [
        "# CSV Data Quality Report",
        "",
        f"**File:** `{safe_cell(filename)}`",
        "",
        "## Dataset overview",
        "",
        f"- Rows: **{result['rows']}**",
        f"- Columns: **{result['columns']}**",
        f"- Duplicate rows: **{result['duplicate_rows']}**",
        "",
        "## Missing values and data types",
        "",
        "| Column | Data type | Missing | Missing % |",
        "| --- | --- | ---: | ---: |",
    ]
    for item in result["column_info"]:
        lines.append(
            f"| {safe_cell(item['name'])} | {safe_cell(item['dtype'])} | "
            f"{item['missing']} | {item['missing_pct']:.2f}% |"
        )

    lines += [
        "", "## Numeric column statistics", "",
        "| Column | Min | Median | Max | Potential IQR outliers |",
        "| --- | ---: | ---: | ---: | ---: |",
    ]
    for item in result["numeric_info"]:
        lines.append(
            f"| {safe_cell(item['name'])} | {display_number(item['min'])} | "
            f"{display_number(item['median'])} | {display_number(item['max'])} | "
            f"{item['potential_outliers']} |"
        )
    if not result["numeric_info"]:
        lines.append("| No numeric columns | - | - | - | - |")

    lines += [
        "", "**Important:** IQR flags *potential* outliers, not confirmed errors.",
        "Review them in context before removing or modifying values.", "",
    ]
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Generate a CSV data-quality report with pandas."
    )
    parser.add_argument("csv_path", type=Path, help="Path to a CSV file")
    parser.add_argument(
        "--output", type=Path, default=Path("reports/report.md"),
        help="Where to save the Markdown report (default: reports/report.md)",
    )
    args = parser.parse_args()

    try:
        df = pd.read_csv(args.csv_path)
        result = inspect_dataframe(df)
        report = create_markdown_report(result, args.csv_path.name)
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(report, encoding="utf-8")
    except (FileNotFoundError, pd.errors.EmptyDataError,
            pd.errors.ParserError, UnicodeError, PermissionError, OSError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    print(f"Report saved to: {args.output}")
    print(f"Rows: {result['rows']} | Columns: {result['columns']} | "
          f"Duplicate rows: {result['duplicate_rows']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
