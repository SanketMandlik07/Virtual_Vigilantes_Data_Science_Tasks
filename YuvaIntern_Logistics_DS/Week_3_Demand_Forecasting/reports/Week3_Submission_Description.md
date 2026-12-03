# Week 3 submission description

This project focuses on developing a machine-learning-based approach for forecasting daily demand in a logistics scenario using Python. A two-year simulated dataset containing 730 daily observations was generated for educational purposes. Pandas and NumPy were used for data preparation and feature engineering, while Matplotlib and Seaborn were used for exploratory analysis and visualization.

Calendar features include year, month, day, weekday, week number, and weekend indicators. Historical demand features include previous-day, seven-day, and fourteen-day lag values, together with seven-day and thirty-day rolling averages. A chronological 80:20 split was used, giving 560 training observations and 140 testing observations.

Four approaches were compared: a Naive Baseline, Linear Regression, Decision Tree Regressor, and Random Forest Regressor. Performance was assessed using MAE, RMSE, R-squared, and MAPE. On this simulated holdout period, Linear Regression achieved the lowest MAE of 17.187 and RMSE of 21.675. The project also includes actual-versus-predicted analysis, prediction-error analysis, feature-importance review, and a recursive 30-day forecast.

The accompanying Word report documents the methodology, evaluation results, visualizations, interpretation, recommendations, and limitations. The dataset is simulated and does not represent actual company shipments or orders; therefore, the results are educational demonstrations and require validation on real operational data before deployment.
