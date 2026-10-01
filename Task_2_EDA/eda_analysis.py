# Task 2 - Exploratory Data Analysis on a Dataset
# Virtual Vigilantes Data Science Internship

import pandas as pd
import matplotlib.pyplot as plt

# Read dataset
df = pd.read_csv("student_performance.csv")

print("First 5 records:")
print(df.head())

print("\nShape of dataset:")
print(df.shape)

print("\nColumn names:")
print(df.columns)

print("\nData types:")
print(df.dtypes)

print("\nMissing values:")
print(df.isnull().sum())

# Descriptive statistics
print("\nDescriptive statistics:")
print(df.describe())

# Average marks
print("\nAverage marks:")
print("Math:", df["Math_Score"].mean())
print("Reading:", df["Reading_Score"].mean())
print("Writing:", df["Writing_Score"].mean())

# Gender count
print("\nNumber of students by gender:")
print(df["Gender"].value_counts())

# Test preparation count
print("\nTest preparation:")
print(df["Test_Preparation"].value_counts())

# Histogram of math scores
plt.figure(figsize=(7, 4))
plt.hist(df["Math_Score"], bins=5, edgecolor="black")
plt.title("Distribution of Math Scores")
plt.xlabel("Math Score")
plt.ylabel("Number of Students")
plt.tight_layout()
plt.show()

# Average score by gender
gender_average = df.groupby("Gender")[
    ["Math_Score", "Reading_Score", "Writing_Score"]
].mean()

print("\nAverage scores by gender:")
print(gender_average)

gender_average.plot(kind="bar", figsize=(8, 5))
plt.title("Average Scores by Gender")
plt.xlabel("Gender")
plt.ylabel("Average Score")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()

# Test preparation vs math score
prep_average = df.groupby("Test_Preparation")["Math_Score"].mean()

print("\nAverage Math Score by Test Preparation:")
print(prep_average)

prep_average.plot(kind="bar", figsize=(7, 4))
plt.title("Test Preparation vs Math Score")
plt.xlabel("Test Preparation")
plt.ylabel("Average Math Score")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()

# Relationship between reading and writing scores
plt.figure(figsize=(7, 5))
plt.scatter(df["Reading_Score"], df["Writing_Score"])
plt.title("Reading Score vs Writing Score")
plt.xlabel("Reading Score")
plt.ylabel("Writing Score")
plt.tight_layout()
plt.show()

# Correlation
print("\nCorrelation between numerical columns:")
print(
    df[["Math_Score", "Reading_Score", "Writing_Score"]].corr()
)

print("\nEDA completed.")
