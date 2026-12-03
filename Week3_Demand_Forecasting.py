"""Educational logistics demand forecasting workflow using simulated daily demand."""
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score, mean_absolute_percentage_error

SEED = 42
OUT = Path("outputs")
OUT.mkdir(exist_ok=True)

# Simulate a reproducible two-year daily demand series.
rng = np.random.default_rng(SEED)
dates = pd.date_range("2024-01-01", periods=730, freq="D")
t = np.arange(len(dates))
weekday = np.where(dates.dayofweek < 5, 18, -12)
seasonality = 22 * np.sin(2 * np.pi * t / 365.25)
trend = 0.035 * t
noise = rng.normal(0, 18, len(dates))
spikes = np.where(rng.random(len(dates)) < 0.025, rng.integers(35, 90, len(dates)), 0)
demand = np.maximum(30, np.round(250 + weekday + seasonality + trend + noise + spikes)).astype(int)
df = pd.DataFrame({"date": dates, "daily_demand": demand})

# Calendar and strictly historical demand features.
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

features = ["year","month","day","day_of_week","week_of_year","is_weekend",
            "lag_1","lag_7","lag_14","rolling_mean_7","rolling_mean_30"]
X, y = model_df[features], model_df.daily_demand
split = int(len(model_df) * 0.80)
X_train, X_test = X.iloc[:split], X.iloc[split:]
y_train, y_test = y.iloc[:split], y.iloc[split:]

models = {
    "Linear Regression": LinearRegression(),
    "Decision Tree": DecisionTreeRegressor(max_depth=6, min_samples_split=10, random_state=SEED),
    "Random Forest": RandomForestRegressor(n_estimators=200, max_depth=10, min_samples_split=5,
                                            random_state=SEED, n_jobs=-1),
}
predictions = [("Naive Baseline", X_test["lag_1"].to_numpy())]
for name, model in models.items():
    model.fit(X_train, y_train)
    predictions.append((name, model.predict(X_test)))

rows = []
for name, pred in predictions:
    rows.append({
        "Model": name,
        "MAE": mean_absolute_error(y_test, pred),
        "RMSE": np.sqrt(mean_squared_error(y_test, pred)),
        "R2": r2_score(y_test, pred),
        "MAPE_percent": mean_absolute_percentage_error(y_test, pred) * 100,
    })
summary = pd.DataFrame(rows).sort_values("MAE")
summary.to_csv(OUT / "model_evaluation_summary.csv", index=False)
print(summary.to_string(index=False))
print("\nEducational example only: data are simulated.")
