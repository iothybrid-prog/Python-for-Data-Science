"""
Practical 02: Exploratory Data Analysis (EDA) Using Python
Course: Python for Data Science
Environment: Google Colab / Python 3

Note: The 20 records are illustrative sample data for classroom learning.
Required libraries: pandas, matplotlib, seaborn
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme(style="whitegrid")

data = {
    "Student_ID": [101, 102, 103, 104, 105, 106, 107, 108, 109, 110,
                   111, 112, 113, 114, 115, 116, 117, 118, 119, 120],
    "Department": ["Computer Science", "Data Science", "Electronics", "Computer Science",
                   "Data Science", "Mechanical", "Electronics", "Computer Science",
                   "Data Science", "Mechanical", "Electronics", "Computer Science",
                   "Data Science", "Mechanical", "Electronics", "Computer Science",
                   "Data Science", "Mechanical", "Electronics", "Data Science"],
    "Study_Hours": [2.5, 3.0, 1.5, 4.0, 2.0, 1.0, 3.5, 2.0, 4.5, 2.5,
                    2.0, 3.0, 1.5, 3.0, 4.0, 1.0, 3.5, 2.0, 2.5, 4.0],
    "Attendance": [85, 92, 78, 95, 80, 70, 88, 82, 98, 76,
                   84, 90, 74, 86, 93, 68, 89, 79, 81, 96],
    "Marks": [72, 81, 64, 89, 68, 55, 79, 66, 94, 63,
              70, 78, 59, 73, 87, 52, 84, 61, 69, 91]
}

df = pd.DataFrame(data)

# 1. Load and preview the dataset
print("\n1. First five records")
print(df.head())
print("\nLast five records")
print(df.tail())

# 2. Dataset dimensions, columns and data types
print("\n2. Shape:", df.shape)
print("Columns:", df.columns.tolist())
print("\nDataset information:")
df.info()

# 3. Descriptive statistics
print("\n3. Descriptive statistics")
print(df.describe())
print("\nSummary of all columns")
print(df.describe(include="all"))

# 4. Missing values
print("\n4. Missing values in original dataset")
print(df.isnull().sum())
df_missing_demo = df.copy()
df_missing_demo.loc[2, "Attendance"] = None
print("\nMissing values in demonstration copy")
print(df_missing_demo.isnull().sum())

# 5. Duplicate records
print("\n5. Duplicate rows in original dataset:", df.duplicated().sum())
df_duplicate_demo = pd.concat([df, df.iloc[[0]]], ignore_index=True)
print("Rows before removing duplicates:", len(df_duplicate_demo))
print("Duplicates found:", df_duplicate_demo.duplicated().sum())
df_duplicate_clean = df_duplicate_demo.drop_duplicates()
print("Rows after removing duplicates:", len(df_duplicate_clean))

# 6. Unique values and value counts
print("\n6. Departments:", df["Department"].unique())
print(df["Department"].value_counts())

# 7. Grouping and aggregation
print("\n7. Department-wise summary")
department_summary = (
    df.groupby("Department")
      .agg(
          Average_Marks=("Marks", "mean"),
          Average_Attendance=("Attendance", "mean"),
          Student_Count=("Student_ID", "count")
      )
      .round(2)
      .sort_values("Average_Marks", ascending=False)
)
print(department_summary)

# 8. Correlation analysis
print("\n8. Correlation matrix")
numeric_columns = ["Study_Hours", "Attendance", "Marks"]
correlation_matrix = df[numeric_columns].corr()
print(correlation_matrix)

plt.figure(figsize=(7, 5))
sns.heatmap(correlation_matrix, annot=True, cmap="Blues", fmt=".2f", vmin=-1, vmax=1)
plt.title("Correlation Between Numerical Variables")
plt.tight_layout()
plt.show()

# 9. Visualisations
plt.figure(figsize=(7, 4))
sns.histplot(data=df, x="Marks", bins=6, kde=True)
plt.title("Distribution of Student Marks")
plt.xlabel("Marks")
plt.ylabel("Number of Students")
plt.tight_layout()
plt.show()

plt.figure(figsize=(9, 4))
sns.boxplot(data=df, x="Department", y="Marks")
plt.title("Distribution of Marks by Department")
plt.xlabel("Department")
plt.ylabel("Marks")
plt.xticks(rotation=15)
plt.tight_layout()
plt.show()

plt.figure(figsize=(8, 4))
average_marks = df.groupby("Department")["Marks"].mean().sort_values(ascending=False)
sns.barplot(x=average_marks.index, y=average_marks.values)
plt.title("Average Marks by Department")
plt.xlabel("Department")
plt.ylabel("Average Marks")
plt.xticks(rotation=15)
plt.tight_layout()
plt.show()

plt.figure(figsize=(7, 4))
sns.scatterplot(data=df, x="Study_Hours", y="Marks", hue="Department", s=80)
plt.title("Study Hours versus Marks")
plt.xlabel("Study Hours per Day")
plt.ylabel("Marks")
plt.tight_layout()
plt.show()

# 10. Summary values and a simple filtered view
print("\n10. Summary observations")
print("Overall average marks:", round(df["Marks"].mean(), 2))
print("Overall average study hours:", round(df["Study_Hours"].mean(), 2))
print("Overall average attendance:", round(df["Attendance"].mean(), 2))
top_department = df.groupby("Department")["Marks"].mean().idxmax()
print("Department with the highest average marks:", top_department)

above_average_study = df[df["Study_Hours"] > df["Study_Hours"].mean()]
print("\nStudents studying above the dataset average:")
print(above_average_study[["Student_ID", "Department", "Study_Hours", "Marks"]])

print("\nEnd of Practical 02")
