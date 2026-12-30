"""Reproducible cleaning for the YuvaIntern Netflix Week 1 project.

Usage:
    python clean_netflix.py netflix_titles.csv cleaned_netflix_titles.csv
"""
import sys
import pandas as pd

if len(sys.argv) != 3:
    raise SystemExit("Usage: python clean_netflix.py INPUT.csv OUTPUT.csv")

source, output = sys.argv[1], sys.argv[2]
df = pd.read_csv(source)
required = ["show_id", "type", "title", "director", "cast", "country",
            "date_added", "release_year", "rating", "duration",
            "listed_in", "description"]
missing_columns = [c for c in required if c not in df.columns]
if missing_columns:
    raise ValueError(f"Missing expected columns: {missing_columns}")

df = df[required].copy()
for col in df.select_dtypes(include="object").columns:
    df[col] = df[col].map(lambda x: x.strip() if isinstance(x, str) else x)

# In this source, three duration strings were shifted into the rating field.
misplaced = df["rating"].astype(str).str.fullmatch(r"\d+\s*min", na=False)
df.loc[misplaced, "duration"] = df.loc[misplaced, "rating"]
df.loc[misplaced, "rating"] = pd.NA

for col in ["director", "cast", "country", "date_added", "rating", "duration"]:
    df[col] = df[col].fillna("Not Available")

valid_dates = df["date_added"] != "Not Available"
parsed = pd.to_datetime(df.loc[valid_dates, "date_added"], format="mixed", errors="coerce")
df.loc[parsed.index, "date_added"] = parsed.dt.strftime("%B %d, %Y")
df["release_year"] = pd.to_numeric(df["release_year"], errors="raise").astype("int64")

df.to_csv(output, index=False, encoding="utf-8-sig")
print(f"Saved {len(df):,} rows; missing cells: {int(df.isna().sum().sum())}")
print(f"Duplicate show_id values: {int(df['show_id'].duplicated().sum())}")
print(f"Duration values moved from rating: {int(misplaced.sum())}")
