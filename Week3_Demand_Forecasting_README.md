# Week 3 – Predictive Modeling for Demand Forecasting

This project demonstrates a daily logistics-demand forecasting workflow using simulated data and scikit-learn.

## Dataset limitation
The submitted notebook generates 730 daily simulated observations from 2024-01-01 through 2025-12-30. This is synthetic educational data, not actual company shipment or order records. It must not be treated as evidence of production forecasting accuracy.

## Recorded evaluation
| Model | MAE | RMSE | R² | MAPE |
|---|---:|---:|---:|---:|
| Naive Baseline | 46.11 | Not captured | Not captured | 19.48% |
| Linear Regression | 17.19 | 21.68 | 0.8356 | 6.84% |
| Decision Tree | 22.03 | 27.52 | 0.7350 | 8.93% |
| Random Forest | 18.70 | 23.16 | 0.8124 | 7.40% |

Linear Regression had the lowest MAE in the recorded chronological holdout comparison.

## Workflow
- 730 synthetic daily records; 700 rows remained after lag/rolling feature preparation.
- Chronological split: 560 training and 140 testing rows.
- Calendar, lagged demand, and shifted rolling-average features.
- Naive baseline, Linear Regression, Decision Tree, and Random Forest comparison.
- Separate recursive 30-day forecast from a final Random Forest model.

## Recorded future forecast
Average: 288.61 units/day. Total: 8,658.27 units over 30 days. These are synthetic forecast values and recursive errors may accumulate.

## Validation note
Test metrics represent rolling one-step-ahead evaluation where prior observed demand is available for lag inputs. The 30-day future forecast is recursive and uses predicted values as subsequent lag inputs. For practical use, validate on real operational data, add external drivers, and use time-series cross-validation with an untouched final test period.

## Dependencies
Python 3, pandas, NumPy, Matplotlib, Seaborn, scikit-learn, Jupyter.
