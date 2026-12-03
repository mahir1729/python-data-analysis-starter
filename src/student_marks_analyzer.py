"""
Student Marks Analyzer
A simple beginner project using Pandas and NumPy.
"""

import pandas as pd
import numpy as np

# Sample data (in a real project this would come from a CSV)
data = {
    "student_id": [1, 2, 3, 4, 5, 6, 7, 8],
    "name": ["Aisha", "Bilal", "Chen", "Diana", "Eshan", "Fatima", "Gopal", "Hana"],
    "math": [78, 92, 65, 88, 70, 95, 60, 85],
    "science": [82, 88, 70, 90, 75, 92, 68, 80],
    "english": [75, 85, 80, 78, 88, 90, 72, 82],
}

df = pd.DataFrame(data)

print("=== Student Marks Dataset ===")
print(df)
print()

# Basic statistics with Pandas
print("=== Average Marks per Subject ===")
print(df[["math", "science", "english"]].mean().round(2))
print()

# Using NumPy for some calculations
marks = df[["math", "science", "english"]].to_numpy()
print("=== Overall Statistics (NumPy) ===")
print(f"Overall average: {np.mean(marks):.2f}")
print(f"Highest mark: {np.max(marks)}")
print(f"Lowest mark: {np.min(marks)}")
print(f"Standard deviation: {np.std(marks):.2f}")
print()

# Total and average per student
df["total"] = df[["math", "science", "english"]].sum(axis=1)
df["average"] = df[["math", "science", "english"]].mean(axis=1).round(2)

print("=== Students with Total & Average ===")
print(df[["name", "total", "average"]].sort_values("average", ascending=False))
print()

# Simple insight
top_student = df.loc[df["average"].idxmax()]
print(f"Top student: {top_student['name']} with average {top_student['average']}")
