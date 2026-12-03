# Week 3 – Predictive Modeling for Demand Forecasting in Logistics

Part of the YuvaIntern Logistics Data Science Analyst Internship.

## Project overview
This project demonstrates a daily logistics-demand forecasting workflow using Python and scikit-learn. It generates a two-year **simulated** demand series (730 daily observations, 2024-01-01 to 2025-12-30), engineers calendar and lag features, compares four forecasting approaches, and produces a recursive 30-day forecast.

> **Important limitation:** the dataset is simulated for learning. It is not real shipment or order data, and the reported metrics must not be interpreted as validated real-world logistics performance.

## Dataset and features
- Target: `daily_demand`
- Calendar: year, month, day, day of week, week of year, weekend flag
- History: 1-, 7-, and 14-day lags; 7- and 30-day rolling means
- 700 rows remain after removing rows without sufficient lag history
- Chronological split: 560 train / 140 test

## Models and holdout results
| Model | MAE | RMSE | R² | MAPE |
|---|---:|---:|---:|---:|
| Linear Regression | 17.187 | 21.675 | 0.836 | 6.843% |
| Random Forest | 18.700 | 23.156 | 0.812 | 7.401% |
| Decision Tree | 22.027 | 27.517 | 0.735 | 8.928% |
| Naive Baseline | 46.107 | 64.310 | -0.447 | 19.48% |

Linear Regression had the lowest MAE on this particular simulated holdout window. These are notebook-recorded metrics, not guarantees of future accuracy.

## Repository contents
- `src/demand_forecasting.py` – reproducible end-to-end Python implementation
- `reports/Week3_Logistics_Demand_Forecasting_Report.docx` – report supplied separately in this chat
- `requirements.txt` – Python dependencies

Run:
```bash
pip install -r requirements.txt
python src/demand_forecasting.py
```

The script creates `data/`, `results/`, and `charts/` outputs. The Jupyter Notebook supplied by the student remains the primary interactive record of the executed workflow; it was not included in this repository commit.
