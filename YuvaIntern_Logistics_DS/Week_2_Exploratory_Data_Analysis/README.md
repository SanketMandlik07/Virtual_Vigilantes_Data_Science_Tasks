# YuvaIntern – Week 2: Exploratory Data Analysis and Visualization

**Dataset:** FAF6 State-level 2022 freight flows  
**Libraries:** Python, Pandas, NumPy, Matplotlib, Seaborn

## Project contents
- `notebooks/Week2_Exploratory_Data_Analysis.ipynb` — Jupyter workflow
- `src/eda_analysis.py` — reproducible Python analysis script
- `data/README.md` — input-data instructions
- `requirements.txt` — dependencies
- `reports/Week2_Submission_Description.txt` — portal description

The full DOCX report, generated chart images, result CSVs and FAF6 metadata workbook are included in the downloadable Week 2 professional package shared with the project owner.

## Setup
1. Install dependencies: `pip install -r requirements.txt`
2. Put the Week 1 cleaned file at `data/FAF6_Cleaned.csv`.
3. Put `FAF6_Metadata.xlsx` at `data/FAF6_Metadata.xlsx`.
4. Run `python src/eda_analysis.py` or open the notebook and run all cells.

## Dataset units
- `tons_2022`: thousand short tons
- `value_2022`: million 2022 constant dollars

## Verified dataset summary
- 599,529 rows and 11 columns
- 0 exact duplicate rows
- Pearson correlation between freight tonnage and value: approximately 0.481
- Truck is the leading domestic mode by aggregate tonnage

## Interpretation limits
FAF6 describes aggregate freight flows, not parcel tracking. Freight value is not cost or profit. The dataset does not directly measure delivery time, carrier performance, vehicle utilization or profitability. IQR outliers are screening flags, not automatically data errors.

## Sources
- BTS FAF overview: https://www.bts.gov/faf
- FAF6 data and metadata: https://faf.ornl.gov/faf6/data/
