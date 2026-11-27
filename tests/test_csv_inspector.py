"""Run with: python -m unittest discover -s tests -v"""
import unittest

import pandas as pd

from csv_inspector import inspect_dataframe, create_markdown_report


class InspectorTests(unittest.TestCase):
    def test_missing_values_and_duplicates(self):
        df = pd.DataFrame({"city": ["Marrakech", "Marrakech", None],
                           "score": [10, 10, None]})
        result = inspect_dataframe(df)
        self.assertEqual(result["duplicate_rows"], 1)
        self.assertEqual(result["column_info"][0]["missing"], 1)
        self.assertEqual(result["rows"], 3)

    def test_potential_outliers(self):
        df = pd.DataFrame({"study_hours": [2, 3, 3, 4, 5, 6, 100]})
        result = inspect_dataframe(df)
        self.assertEqual(result["numeric_info"][0]["potential_outliers"], 1)

    def test_empty_dataframe_with_columns(self):
        df = pd.DataFrame(columns=["name", "score"])
        result = inspect_dataframe(df)
        self.assertEqual(result["rows"], 0)
        self.assertEqual(result["column_info"][0]["missing_pct"], 0.0)

    def test_report_creation(self):
        df = pd.DataFrame({"score": [10, 20]})
        report = create_markdown_report(inspect_dataframe(df), "sample.csv")
        self.assertIn("# CSV Data Quality Report", report)
        self.assertIn("sample.csv", report)
        self.assertIn("Potential IQR outliers", report)


if __name__ == "__main__":
    unittest.main()
