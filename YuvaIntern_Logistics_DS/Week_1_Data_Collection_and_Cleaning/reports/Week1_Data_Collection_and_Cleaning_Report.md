# Week 1 Report — Data Collection and Cleaning Strategies in Logistics

**Internship:** YuvaIntern — Logistics Data Science Analyst  
**Prepared by:** Sanket Mandlik, T.Y. B.Sc. Computer Science  
**Tools:** Python, Jupyter Notebook, Pandas, NumPy

## 1. Objective
Select a public logistics dataset, load it into Python, inspect its metadata, identify data-quality issues, and prepare a reproducible cleaning workflow.

## 2. Dataset and source
The selected dataset is the Freight Analysis Framework (FAF6) State-level 2022 freight-flow dataset from the Bureau of Transportation Statistics / Oak Ridge National Laboratory. It represents aggregated freight flows, not individual parcel tracking records.

- Official overview: https://www.bts.gov/faf
- Official State CSV ZIP: https://faf.ornl.gov/faf6/data/Download_Files/ZIP/FAF6.0_State.zip
- Initial size: 599,529 rows × 11 columns.
- `tons_2022`: thousand short tons.
- `value_2022`: million dollars in 2022 constant dollars.

The metadata workbook includes reference sheets for states, domestic and foreign FAF zones, commodity groups, modes, trade types, distance bands, and the data dictionary.

## 3. Collection and inspection
The CSV was loaded with Pandas `read_csv()`; the metadata workbook was inspected with `ExcelFile()` and `read_excel()`. The notebook uses `head()`, `tail()`, `info()`, and `describe()` to inspect sample rows, data types, and numeric summaries.

## 4. Data-quality results

| Check | Result |
|---|---:|
| Rows | 599,529 |
| Columns | 11 |
| Exact duplicate rows | 0 |
| Negative `tons_2022` | 0 |
| Negative `value_2022` | 0 |
| Zero `value_2022` records | 41 |

### Missing-value counts

| Column | Missing count | Missing (%) |
|---|---:|---:|
| fr_orig | 369,480 | 61.63 |
| dms_origst | 0 | 0.00 |
| dms_destst | 0 | 0.00 |
| fr_dest | 385,065 | 64.23 |
| fr_inmode | 369,480 | 61.63 |
| dms_mode | 0 | 0.00 |
| fr_outmode | 385,065 | 64.23 |
| sctg2 | 0 | 0.00 |
| trade_type | 0 | 0.00 |
| tons_2022 | 0 | 0.00 |
| value_2022 | 0 | 0.00 |

## 5. Missing-value interpretation
Missing values in foreign-region and foreign-mode columns are trade-type-dependent. For domestic records (`trade_type = 1`), all four foreign fields are 100% missing. For imports (`trade_type = 2`), `fr_orig` and `fr_inmode` are complete, while `fr_dest` and `fr_outmode` are 100% missing. For exports (`trade_type = 3`), the reverse pattern occurs.

This is consistent with structural/not-applicable fields, not necessarily data-entry failures. The workflow preserves these nulls rather than filling them with zero or deleting records.

## 6. Cleaning methodology
1. Created a working copy to preserve the originally loaded DataFrame.
2. Checked exact duplicate rows and applied `drop_duplicates()` defensively; zero rows were removed.
3. Checked negative tonnage and freight value; none were found.
4. Confirmed the two numeric measures contain no missing values.
5. Preserved trade-type-dependent nulls in foreign fields.
6. Exported the resulting data as `output/FAF6_Cleaned.csv`.

## 7. Results and conclusion
The output retains all 599,529 rows and 11 columns. The workflow did not force missing values to zero or remove valid records merely to achieve a zero-null report. The key result is a documented, reproducible cleaning process that preserves the meaning of the source data.

## 8. Challenges and decisions
The main challenge was distinguishing structurally inapplicable fields from missing values that require correction. Grouping missingness by trade type exposed the pattern and supported the decision to preserve those nulls. The output file is correctly named with a `.csv` extension because it contains comma-separated text.

## 9. Reproducibility
Keep the source CSV and metadata workbook in `Data/`. Run the Jupyter notebook from the project root or `notebooks/`, or run `python src/clean_data.py`. The cleaned output is written to `output/FAF6_Cleaned.csv`.
