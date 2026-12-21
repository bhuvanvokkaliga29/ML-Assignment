"""Verification tests for ML-Assignment datasets, schemas, and Jupyter notebooks."""

import json
import unittest
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent


class TestMLAssignments(unittest.TestCase):
    EXPECTED_DATASETS = {
        "Exercise 1/Salary_Data.csv": (30, ["YearsExperience", "Salary"]),
        "Exercise 2/50_Startups.csv": (50, ["R&D Spend", "Administration", "Marketing Spend", "State", "Profit"]),
        "Exercise 3/insurance_pre.csv": (1338, ["age", "sex", "bmi", "children", "smoker", "charges"]),
        "Exercise 4/insurance_pre.csv": (1338, ["age", "sex", "bmi", "children", "smoker", "charges"]),
        "Exercise 5/Social_Network_Ads.csv": (400, ["User ID", "Gender", "Age", "EstimatedSalary", "Purchased"]),
    }

    def test_all_exercise_datasets_load_with_expected_schema(self):
        for rel_path, (expected_rows, expected_cols) in self.EXPECTED_DATASETS.items():
            path = ROOT / rel_path
            self.assertTrue(path.exists(), f"Missing dataset: {rel_path}")
            df = pd.read_csv(path)
            self.assertEqual(len(df), expected_rows, f"Unexpected row count in {rel_path}")
            self.assertEqual(list(df.columns), expected_cols, f"Unexpected columns in {rel_path}")
            self.assertFalse(df.isna().any().any(), f"Unexpected missing values in {rel_path}")

    def test_all_notebooks_are_valid_json_with_code_cells(self):
        notebooks = sorted(ROOT.glob("Exercise */*.ipynb"))
        self.assertEqual(len(notebooks), 5)
        for nb_path in notebooks:
            data = json.loads(nb_path.read_text(encoding="utf-8"))
            self.assertIn("cells", data)
            code_cells = [c for c in data["cells"] if c.get("cell_type") == "code" and "".join(c.get("source", [])).strip()]
            self.assertGreater(len(code_cells), 0, f"Notebook has no non-empty code cells: {nb_path.name}")


if __name__ == "__main__":
    unittest.main()
