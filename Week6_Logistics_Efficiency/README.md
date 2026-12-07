# Week 6 – Logistics Efficiency Improvement Using Data Science

This project integrates data preparation, exploratory data analysis, predictive modelling, and optimization using the FAF6 aggregate freight-flow dataset.

## Project structure
- `notebooks/Week6_Final_Project.ipynb` — main annotated Jupyter notebook
- `data/` — place `FAF6_Cleaned.csv` here (dataset intentionally not committed)
- `outputs/charts/` — generated visualizations
- `reports/` — final DOCX report

## How to run
1. Install dependencies from `requirements.txt`.
2. Place `FAF6_Cleaned.csv` in the `data/` folder.
3. Open the notebook in Jupyter and run all cells from top to bottom.

## Important interpretation
The saved Random Forest test R² is approximately 0.0056, which indicates very weak predictive performance. The optimization's reported 1% cost reduction is based on hypothetical costs and capacity assumptions, not measured real-world savings. FAF6 is aggregate freight-flow data, not shipment-level delivery data. These limitations must be considered when interpreting results.
