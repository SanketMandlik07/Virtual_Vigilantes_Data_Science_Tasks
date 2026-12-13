# Task 2 - Exploratory Data Analysis

## Virtual Vigilantes Data Science Internship

### Objective

The objective of this task is to perform Exploratory Data Analysis (EDA) on student performance data and understand patterns in students' academic scores.

### Dataset and limitations

The committed CSV contains **20 illustrative student records**. It is a small practice sample, not a representative or official education dataset. Any group differences are descriptive only and should not be generalized to a wider student population.

The dataset contains student information and scores in:

* Math
* Reading
* Writing

It also includes information such as gender and test preparation status.

### Technologies Used

* Python
* Pandas
* Matplotlib

### EDA Performed

The following analysis was performed:

1. Displayed the first five records
2. Checked the dataset shape
3. Examined column names and data types
4. Checked for missing values
5. Generated descriptive statistics
6. Calculated average scores
7. Compared average scores by gender
8. Analyzed test preparation and math scores
9. Examined the relationship between reading and writing scores

### Visualizations

#### Distribution of Math Scores

![Math Score Distribution](screenshots/math_distribution.png)

#### Average Scores by Gender

![Average Scores by Gender](screenshots/gender_average.png)

#### Test Preparation vs Math Score

![Test Preparation vs Math Score](screenshots/test_preparation.png)

#### Reading Score vs Writing Score

![Reading Score vs Writing Score](screenshots/reading_writing.png)

### How to Run

Install the required libraries:

```bash
pip install -r requirements.txt
```

Run the Python program:

```bash
python eda_analysis.py
```

### Conclusion

The analysis helps identify patterns in student performance and shows relationships between different academic scores and student-related factors.
