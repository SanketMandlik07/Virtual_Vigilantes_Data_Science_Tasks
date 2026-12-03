from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score, mean_absolute_percentage_error

RANDOM_STATE = 42
ROOT = Path(__file__).resolve().parents[1]
DATA, RESULTS, CHARTS = ROOT / "data", ROOT / "results", ROOT / "charts"
for folder in (DATA, RESULTS, CHARTS):
    folder.mkdir(parents=True, exist_ok=True)

# Generate a reproducible simulated two-year daily demand series.
rng = np.random.default_rng(RANDOM_STATE)
dates = pd.date_range("2024-01-01", periods=730, freq="D")
demand = []
for i, date in enumerate(dates):
    weekday = 100 if date.dayofweek < 5 else 0
    seasonal = 18 * np.sin(2 * np.pi * i / 365.25)
    trend = 0.035 * i
    noise = rng.normal(0, 12)
    spike = rng.choice([0, 45, 80], p=[0.97, 0.02, 0.01])
    demand.append(max(20, round(170 + weekday + seasonal + trend + noise + spike)))
df = pd.DataFrame({"date": dates, "daily_demand": demand})
df.to_csv(DATA / "simulated_logistics_demand.csv", index=False)

# Engineer calendar and strictly historical lag/rolling features.
df["year"] = df.date.dt.year
df["month"] = df.date.dt.month
df["day"] = df.date.dt.day
df["day_of_week"] = df.date.dt.dayofweek
df["week_of_year"] = df.date.dt.isocalendar().week.astype(int)
df["is_weekend"] = (df.day_of_week >= 5).astype(int)
for lag in (1, 7, 14):
    df[f"lag_{lag}"] = df.daily_demand.shift(lag)
df["rolling_mean_7"] = df.daily_demand.shift(1).rolling(7).mean()
df["rolling_mean_30"] = df.daily_demand.shift(1).rolling(30).mean()
model_df = df.dropna().copy()
features = ["year", "month", "day", "day_of_week", "week_of_year", "is_weekend",
            "lag_1", "lag_7", "lag_14", "rolling_mean_7", "rolling_mean_30"]
X, y = model_df[features], model_df.daily_demand
split = int(len(model_df) * 0.8)
X_train, X_test = X.iloc[:split], X.iloc[split:]
y_train, y_test = y.iloc[:split], y.iloc[split:]

models = {
    "Naive Baseline": None,
    "Linear Regression": LinearRegression(),
    "Decision Tree": DecisionTreeRegressor(max_depth=6, min_samples_split=10, random_state=RANDOM_STATE),
    "Random Forest": RandomForestRegressor(n_estimators=200, max_depth=10, min_samples_split=5,
                                           random_state=RANDOM_STATE, n_jobs=-1)
}
predictions = {"Naive Baseline": X_test["lag_1"].to_numpy()}
for name, model in models.items():
    if model is not None:
        model.fit(X_train, y_train)
        predictions[name] = model.predict(X_test)

rows = []
for name, pred in predictions.items():
    rows.append({
        "Model": name,
        "MAE": mean_absolute_error(y_test, pred),
        "RMSE": np.sqrt(mean_squared_error(y_test, pred)),
        "R2 Score": r2_score(y_test, pred),
        "MAPE (%)": mean_absolute_percentage_error(y_test, pred) * 100
    })
evaluation = pd.DataFrame(rows).sort_values("MAE")
evaluation.to_csv(RESULTS / "model_evaluation_summary.csv", index=False)
pd.DataFrame({"Date": model_df.date.iloc[split:], "Actual": y_test.to_numpy(),
              **{f"{k} Prediction": v for k, v in predictions.items()}}).to_csv(
                  RESULTS / "all_model_predictions.csv", index=False)

# Save actual-versus-predicted chart and model comparison.
plt.figure(figsize=(13, 5))
plt.plot(model_df.date.iloc[split:], y_test.to_numpy(), label="Actual")
for name, pred in predictions.items():
    plt.plot(model_df.date.iloc[split:], pred, label=name, alpha=0.75)
plt.title("Actual vs Predicted Daily Demand"); plt.xlabel("Date"); plt.ylabel("Demand")
plt.legend(); plt.tight_layout(); plt.savefig(CHARTS / "actual_vs_predicted.png", dpi=200); plt.close()

plt.figure(figsize=(9, 5))
sns.barplot(data=evaluation, x="Model", y="MAE")
plt.xticks(rotation=20); plt.title("Model Comparison (MAE)")
plt.tight_layout(); plt.savefig(CHARTS / "model_comparison_mae.png", dpi=200); plt.close()

# Retrain Random Forest on all observations for a recursive 30-day outlook.
final_model = RandomForestRegressor(n_estimators=200, max_depth=10, min_samples_split=5,
                                    random_state=RANDOM_STATE, n_jobs=-1)
final_model.fit(X, y)
history = model_df.daily_demand.astype(float).tolist()
last_date = model_df.date.max()
future = []
for step in range(1, 31):
    dt = last_date + pd.Timedelta(days=step)
    row = pd.DataFrame([{
        "year": dt.year, "month": dt.month, "day": dt.day, "day_of_week": dt.dayofweek,
        "week_of_year": int(dt.isocalendar().week), "is_weekend": int(dt.dayofweek >= 5),
        "lag_1": history[-1], "lag_7": history[-7], "lag_14": history[-14],
        "rolling_mean_7": np.mean(history[-7:]), "rolling_mean_30": np.mean(history[-30:])
    }])
    pred = max(0, float(final_model.predict(row[features])[0]))
    future.append({"date": dt, "predicted_demand": round(pred, 2)})
    history.append(pred)
forecast = pd.DataFrame(future)
forecast.to_csv(RESULTS / "30_day_demand_forecast.csv", index=False)

plt.figure(figsize=(12, 5))
plt.plot(model_df.date.tail(60), model_df.daily_demand.tail(60), label="Historical")
plt.plot(forecast.date, forecast.predicted_demand, "--o", label="30-day forecast", markersize=3)
plt.title("Recursive 30-Day Demand Forecast"); plt.xlabel("Date"); plt.ylabel("Demand")
plt.legend(); plt.tight_layout(); plt.savefig(CHARTS / "30_day_forecast.png", dpi=200); plt.close()

print(evaluation.round(3).to_string(index=False))
print(f"Forecast average: {forecast.predicted_demand.mean():.2f}")
print(f"Forecast total: {forecast.predicted_demand.sum():.2f}")
print(f"Outputs saved under: {ROOT}")
