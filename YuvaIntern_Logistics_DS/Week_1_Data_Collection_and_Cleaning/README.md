# YuvaIntern — Logistics Data Science Analyst | Week 1

**Task:** Data Collection and Cleaning Strategies in Logistics  
**Dataset:** Freight Analysis Framework (FAF6), State-level 2022 freight flows  
**Tools:** Python, Jupyter Notebook, Pandas, NumPy

## Objective
Build a reproducible workflow to load a public logistics dataset, inspect its metadata, audit data quality, and export an analysis-ready CSV.

## Dataset
The FAF6 State dataset contains 599,529 rows and 11 columns. It describes aggregated freight flows, not individual parcel tracking events. The accompanying metadata workbook documents state codes, zones, commodity groups, modes, trade types, and field definitions.

- BTS overview: https://www.bts.gov/faf
- Official State CSV ZIP: https://faf.ornl.gov/faf6/data/Download_Files/ZIP/FAF6.0_State.zip

Place `FAF6.0_State.csv` and `FAF6_Metadata.xlsx` in `Data/`. The metadata workbook is included; the large source CSV is excluded from Git and can be downloaded from the official link.

## Verified quality findings
- Records: **599,529**
- Columns: **11**
- Exact duplicate rows: **0**
- Negative `tons_2022`: **0**
- Negative `value_2022`: **0**
- Missing foreign-region/mode fields follow the `trade_type` pattern and are treated as structural/not-applicable nulls.
- All rows are retained; nulls are not indiscriminately imputed or dropped.

## Cleaning rationale
The foreign-region and foreign-mode columns are not applicable to every trade type. The workflow therefore preserves these nulls rather than filling them with zero or deleting valid records. The cleaned CSV is saved locally as `output/FAF6_Cleaned.csv`.

## Project layout
```text
Week_1_Data_Collection_and_Cleaning/
├── Data/
│   ├── README.md
│   └── FAF6_Metadata.xlsx
├── notebooks/
│   └── Week1_Data_Collection_and_Cleaning.ipynb
├── output/
├── reports/
│   ├── Week1_Data_Collection_and_Cleaning_Report.md
│   └── Week1_Submission_Description.txt
├── src/
│   └── clean_data.py
├── .gitignore
└── requirements.txt
```

## Setup and run
```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python src/clean_data.py
```

Or open and run all cells in the Jupyter notebook. The notebook works when Jupyter starts in the project root or in `notebooks/`.

## Author
Sanket Mandlik — T.Y. B.Sc. Computer Science
