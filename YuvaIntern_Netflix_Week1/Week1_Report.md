# Week 1 Report — Find and Clean the Data

## About the Data
The Netflix Movies and TV Shows dataset is a public catalogue of titles available on Netflix. It contains 8,807 records and 12 columns. Each row represents one movie or TV show. The columns include show ID, type, title, director, cast, country, date added, release year, rating, duration, genre/category labels and description.

Dataset source: https://www.kaggle.com/datasets/shivamb/netflix-shows

## Initial Data Quality
The original dataset contained 4,307 blank cells: director 2,634; cast 825; country 831; date_added 10; rating 4; duration 3. There were no duplicate show IDs and no fully duplicated rows.

## Cleaning Changes
- Preserved the original dataset in a separate worksheet.
- Trimmed leading/trailing spaces in text fields.
- Replaced missing values in director, cast, country, date_added, rating and duration with “Not Available”.
- Found three duration values incorrectly placed in rating (74 min, 84 min and 66 min), moved them to duration, and marked rating “Not Available”.
- Standardized valid date_added values to Month DD, YYYY.
- Retained all 8,807 records; no duplicate rows or IDs were found.

## Validation
After cleaning, the 12 data columns contained 0 blank cells. All 8,807 records were retained. Duplicate show IDs remained at 0.

## Questions Asked
1. How many titles are movies and how many are TV shows?
2. Which release years have the highest number of titles?
3. Which countries contribute the most titles?
4. What are the most common content ratings?
5. Which genres or category labels appear most frequently?

## Limitations
This catalogue does not contain viewing figures, audience ratings, subscription activity or current availability. “Not Available” indicates that the source did not provide the value; it does not imply that the title has no director, cast or country. Country and genre fields may contain multiple comma-separated values and should be split carefully during later analysis.
