# Machine Learning Assignments

A collection of five supervised machine learning exercises covering regression and classification workflows in Python with `scikit-learn`, `pandas`, and Jupyter notebooks.

## Exercises Overview

| Exercise | Algorithm / Task | Dataset | Shape | Target Column |
| :--- | :--- | :--- | :--- | :--- |
| **Exercise 1** | Simple Linear Regression | `Exercise 1/Salary_Data.csv` | 30 × 2 | `Salary` |
| **Exercise 2** | Multiple Linear Regression | `Exercise 2/50_Startups.csv` | 50 × 5 | `Profit` |
| **Exercise 3** | AdaBoost Regression | `Exercise 3/insurance_pre.csv` | 1,338 × 6 | `charges` |
| **Exercise 4** | Random Forest Classifier | `Exercise 4/insurance_pre.csv` | 1,338 × 6 | `charges` / derived class |
| **Exercise 5** | Support Vector Machine (SVM) Classification | `Exercise 5/Social_Network_Ads.csv` | 400 × 5 | `Purchased` |

## Setup & Usage

```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
pip install -r requirements.txt
jupyter notebook
```

## Verification Tests

Run the dataset schema and notebook structure verification suite:

```bash
python -m unittest discover -s tests -v
```
