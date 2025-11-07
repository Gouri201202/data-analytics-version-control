"""
Data Cleaning and Basic Analytics Example
-----------------------------------------
This script demonstrates a simple data cleaning and analysis process
for a small analytics dataset.

Steps:
1. Load raw data (simulated using pandas DataFrame)
2. Handle missing values
3. Remove duplicates
4. Detect and handle outliers
5. Convert data types
6. Perform summary analytics
7. Save cleaned data and summary report

"""

import pandas as pd
import numpy as np

# ----------------------------
# 1. Simulate a raw dataset
# ----------------------------
raw_data = {
    "Employee_ID": [101, 102, 103, 104, 105, 105, 106, None],
    "Department": ["HR", "Finance", "Finance", "IT", "HR", "HR", "IT", "Finance"],
    "Age": [29, 35, None, 42, 23, 23, 30, 27],
    "Salary": [48000, 55000, 60000, 72000, 39000, 39000, 85000, None],
    "Experience_Years": [3, 7, 8, 12, 1, 1, 10, 5]
}

df = pd.DataFrame(raw_data)

print("\n📊 RAW DATA:\n", df)

# ----------------------------
# 2. Handle Missing Values
# ----------------------------
print("\n🔍 Checking for missing values:\n", df.isnull().sum())

# Fill missing Employee_ID with a placeholder (-1)
df["Employee_ID"] = df["Employee_ID"].fillna(-1)

# Fill missing Age and Salary with their column mean
df["Age"].fillna(df["Age"].mean(), inplace=True)
df["Salary"].fillna(df["Salary"].mean(), inplace=True)

# ----------------------------
# 3. Remove Duplicate Rows
# ----------------------------
before = len(df)
df = df.drop_duplicates()
after = len(df)
print(f"\n🧹 Removed {before - after} duplicate rows")

# ----------------------------
# 4. Detect Outliers (Salary)
# ----------------------------
Q1 = df["Salary"].quantile(0.25)
Q3 = df["Salary"].quantile(0.75)
IQR = Q3 - Q1
lower = Q1 - 1.5 * IQR
upper = Q3 + 1.5 * IQR

outliers = df[(df["Salary"] < lower) | (df["Salary"] > upper)]
print(f"\n🚨 Outliers detected based on Salary:\n{outliers}")

# Optionally cap outliers to upper/lower bounds
df["Salary"] = np.where(df["Salary"] > upper, upper, df["Salary"])
df["Salary"] = np.where(df["Salary"] < lower, lower, df["Salary"])

# ----------------------------
# 5. Convert Data Types
# ----------------------------
df["Employee_ID"] = df["Employee_ID"].astype(int)
df["Department"] = df["Department"].astype("category")

# ----------------------------
# 6. Basic Analytics
# ----------------------------
print("\n📈 Basic Summary Statistics:\n", df.describe())

dept_summary = (
    df.groupby("Department")[["Salary", "Experience_Years"]]
      .agg(["mean", "min", "max"])
      .round(2)
)
print("\n🏢 Department-wise Summary:\n", dept_summary)

# ----------------------------
# 7. Save Outputs
# ----------------------------
df.to_csv("cleaned_employee_data.csv", index=False)
dept_summary.to_csv("department_summary.csv")

print("\n✅ Cleaning complete!")
print("Cleaned dataset saved as cleaned_employee_data.csv")
print("Summary report saved as department_summary.csv")
