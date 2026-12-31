# Practical 02: Exploratory Data Analysis (EDA) Using Python

## Aim
To perform Exploratory Data Analysis (EDA) using Python to understand the characteristics, distribution, quality and relationships present in a dataset.

## Learning Objectives
After completing this practical, students should be able to:
- Load and inspect tabular data using Pandas.
- Identify the dimensions, data types and summary statistics of a dataset.
- Detect missing values and duplicate records.
- Explore categorical and numerical variables.
- Perform grouping, aggregation and correlation analysis.
- Create basic visualisations to communicate findings.

## Software Requirements
- Python 3
- Google Colab
- Pandas, Matplotlib and Seaborn (available in the standard Colab environment)

## Dataset
This practical uses a small illustrative Student Performance dataset created within the notebook and Python script. It contains 20 sample records and the following fields:

| Column | Description |
|---|---|
| `Student_ID` | Unique student identifier |
| `Department` | Student's department |
| `Study_Hours` | Average study hours per day |
| `Attendance` | Attendance percentage |
| `Marks` | Examination marks |

The sample values are for learning and demonstration only. They are not collected institutional or real student records.

## Practical Contents
1. Create and load the sample dataset.
2. Display the first and last records.
3. Check dataset shape, columns and data types.
4. Generate descriptive statistics.
5. Identify missing values.
6. Identify and handle duplicate records.
7. Explore unique values and value counts.
8. Perform grouping and aggregation.
9. Examine correlation between numerical variables.
10. Visualise data using histograms, box plots, bar charts and a scatter plot.

## Files in This Folder
| File | Description |
|---|---|
| `README.md` | Practical overview and execution instructions |
| `Practical_02_EDA.ipynb` | Google Colab notebook with explanations, code and exercises |
| `Practical_02_EDA.py` | Python source code for the practical |

## How to Run in Google Colab
1. Open [Google Colab](https://colab.research.google.com/).
2. Select **File → Upload notebook**.
3. Upload `Practical_02_EDA.ipynb`.
4. Run the cells in order using **Runtime → Run all**.
5. Inspect the printed results and charts. Complete the practice tasks.

## How to Run the Python File
Run the file in an environment with Pandas, Matplotlib and Seaborn installed:

```bash
python Practical_02_EDA.py
```

## Practice Tasks
1. Add a new column named `Result` that contains `Pass` for marks of 40 or more and `Needs Improvement` otherwise.
2. Find the department with the highest average marks.
3. Plot a bar chart showing average attendance by department.
4. Identify students whose study hours are above the dataset average.
5. Write three observations supported by the summary statistics or visualisations.

## Expected Learning Outcome
Students will be able to inspect a dataset, identify common data-quality issues, summarise numerical and categorical variables, explore relationships and communicate initial findings using visualisations.

---
**Practical 02 | Python for Data Science**
