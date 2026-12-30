# YuvaIntern Week 1 — Netflix Data Cleaning

This folder documents the Week 1 data preparation project for the YuvaIntern Data Analytics Winter Internship.

## Dataset
- Source: [Netflix Movies and TV Shows — Kaggle](https://www.kaggle.com/datasets/shivamb/netflix-shows)
- Shape: 8,807 records × 12 columns
- Duplicate `show_id` values: 0
- Fully duplicated rows: 0

## Data-quality findings
| Field | Missing values before cleaning |
|---|---:|
| director | 2,634 |
| cast | 825 |
| country | 831 |
| date_added | 10 |
| rating | 4 |
| duration | 3 |
| **Total** | **4,307** |

## Cleaning performed
1. Kept the original data separate from the cleaned data.
2. Trimmed leading and trailing whitespace from text fields.
3. Replaced missing values in director, cast, country, date_added, rating and duration with `Not Available`.
4. Corrected three misplaced duration values found in the rating field: 74 min, 84 min and 66 min. These were moved to duration; rating was marked `Not Available`.
5. Standardized valid `date_added` values to Month DD, YYYY.
6. Kept all 8,807 records because no duplicate IDs or complete duplicate rows were found.

## Validation
- Missing cells after cleaning: 0
- Records retained: 8,807
- Duplicate IDs after cleaning: 0
- Misplaced duration values corrected: 3

## Five analysis questions
1. How many titles are movies and how many are TV shows?
2. Which release years have the highest number of titles?
3. Which countries contribute the most titles?
4. What are the most common content ratings?
5. Which genres or category labels appear most frequently?

## Deliverables
The downloadable project package prepared for this task contains:
- `Netflix_Week1_Cleaned_Dataset.xlsx` — Original_Data, Cleaned_Data, Cleaning_Summary and Missing_Value_Analysis worksheets.
- `YuvaIntern_Week1_Data_Cleaning_Report.docx` — report with before/after evidence and the five analysis questions.
- `01_before_cleaning.png` and `02_after_cleaning.png` — data-quality evidence images.

## Reproducibility
See `clean_netflix.py` for the cleaning logic. The script expects a local CSV export of the Kaggle dataset.
