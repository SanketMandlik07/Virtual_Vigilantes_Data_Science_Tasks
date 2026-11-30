"""Week 2 FAF6 logistics exploratory data analysis.

Expected inputs:
  data/FAF6_Cleaned.csv
  data/FAF6_Metadata.xlsx

Outputs:
  charts/*.png
  results/*.csv
"""
from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
CHARTS = ROOT / "charts"
RESULTS = ROOT / "results"
CHARTS.mkdir(exist_ok=True)
RESULTS.mkdir(exist_ok=True)

csv_path = DATA / "FAF6_Cleaned.csv"
metadata_path = DATA / "FAF6_Metadata.xlsx"
if not csv_path.exists():
    raise FileNotFoundError(f"Missing {csv_path}. See data/README.md.")

df = pd.read_csv(csv_path)
print("Shape:", df.shape)
print("Exact duplicates:", df.duplicated().sum())
print("Tonnage total (thousand short tons):", df["tons_2022"].sum())
print("Freight value total (million 2022 dollars):", df["value_2022"].sum())

state_map = commodity_map = mode_map = trade_map = {}
if metadata_path.exists():
    state_map = pd.read_excel(metadata_path, sheet_name="State").set_index("Numeric Label")["Description"].to_dict()
    commodity_map = pd.read_excel(metadata_path, sheet_name="Commodity (SCTG2)").set_index("Numeric Label")["Description"].to_dict()
    mode_map = pd.read_excel(metadata_path, sheet_name="Mode").set_index("Numeric Label")["Description"].to_dict()
    trade_map = pd.read_excel(metadata_path, sheet_name="Trade Type").set_index("Numeric Label")["Description"].to_dict()

# Descriptive statistics and missingness
df.describe().T.to_csv(RESULTS / "descriptive_statistics.csv")
df.isna().sum().rename("missing_count").to_csv(RESULTS / "missing_values.csv")

# Histograms: log x-axis reveals the long-tailed distributions.
sns.set_theme(style="whitegrid")
for col, name in [
    ("tons_2022", "01_freight_tonnage_histogram.png"),
    ("value_2022", "02_freight_value_histogram.png"),
]:
    values = df.loc[df[col] > 0, col]
    fig, ax = plt.subplots(figsize=(9, 5.5))
    bins = np.logspace(np.log10(values.min()), np.log10(values.max()), 45)
    ax.hist(values, bins=bins, edgecolor="black")
    ax.set_xscale("log")
    ax.set(title=f"Distribution of {col}", xlabel=f"{col} (log scale)", ylabel="Record count")
    fig.tight_layout()
    fig.savefig(CHARTS / name, dpi=180)
    plt.close(fig)

# Scatter plot: plot a reproducible sample; calculate correlation on all rows.
correlation = df["tons_2022"].corr(df["value_2022"])
sample = df.sample(min(15000, len(df)), random_state=42)
fig, ax = plt.subplots(figsize=(9, 5.5))
ax.scatter(sample["tons_2022"], sample["value_2022"], alpha=0.2, s=10)
ax.set_xscale("symlog", linthresh=0.01)
ax.set_yscale("symlog", linthresh=0.01)
ax.set(title=f"Tonnage vs Value (sample; full-data r={correlation:.3f})",
       xlabel="Thousand short tons (symlog)", ylabel="Million 2022 dollars (symlog)")
fig.tight_layout()
fig.savefig(CHARTS / "03_tonnage_vs_value_scatter.png", dpi=180)
plt.close(fig)
pd.DataFrame({"pearson_correlation":[correlation]}).to_csv(RESULTS / "correlation.csv", index=False)

# Trade type summary and box plot.
trade = df.groupby("trade_type").agg(
    records=("tons_2022","size"),
    total_tonnage=("tons_2022","sum"),
    total_value=("value_2022","sum"),
    median_tonnage=("tons_2022","median")
).reset_index()
trade["trade_type_name"] = trade["trade_type"].map(trade_map)
trade.to_csv(RESULTS / "trade_type_summary.csv", index=False)

fig, ax = plt.subplots(figsize=(9, 5.5))
sns.boxplot(data=df, x="trade_type", y="tons_2022", showfliers=False, ax=ax)
ax.set_yscale("log")
ax.set(title="Freight Tonnage by Trade Type", xlabel="Trade type code",
       ylabel="Thousand short tons (log scale)")
fig.tight_layout()
fig.savefig(CHARTS / "04_tonnage_by_trade_type_boxplot.png", dpi=180)
plt.close(fig)

# Transportation mode summary.
mode = df.groupby("dms_mode").agg(
    records=("tons_2022","size"),
    total_tonnage=("tons_2022","sum"),
    total_value=("value_2022","sum")
).reset_index()
mode["mode_name"] = mode["dms_mode"].map(mode_map)
mode.to_csv(RESULTS / "transportation_mode_summary.csv", index=False)
fig, ax = plt.subplots(figsize=(10, 6))
mode.sort_values("total_tonnage").plot.barh(x="mode_name", y="total_tonnage", ax=ax, legend=False)
ax.set(title="Aggregate Freight Tonnage by Domestic Mode", xlabel="Thousand short tons", ylabel="")
fig.tight_layout()
fig.savefig(CHARTS / "05_tonnage_by_transport_mode.png", dpi=180)
plt.close(fig)

# Commodity and state-level summaries.
commodity = df.groupby("sctg2")["tons_2022"].sum().nlargest(10).rename("total_tonnage").reset_index()
commodity["commodity_name"] = commodity["sctg2"].map(commodity_map)
commodity.to_csv(RESULTS / "top_10_commodities.csv", index=False)

for col, mapping, output in [
    ("dms_origst", state_map, "top_10_origin_states.csv"),
    ("dms_destst", state_map, "top_10_destination_states.csv"),
]:
    top = df.groupby(col)["tons_2022"].sum().nlargest(10).rename("total_tonnage").reset_index()
    top["state_name"] = top[col].map(mapping)
    top.to_csv(RESULTS / output, index=False)

# IQR outlier screening; flags are not automatic data errors.
outlier_rows = []
for col in ["tons_2022", "value_2022"]:
    q1, q3 = df[col].quantile([0.25, 0.75])
    iqr = q3 - q1
    lower, upper = q1 - 1.5 * iqr, q3 + 1.5 * iqr
    count = int(((df[col] < lower) | (df[col] > upper)).sum())
    outlier_rows.append({"variable":col, "lower_fence":lower, "upper_fence":upper,
                         "outlier_count":count, "outlier_percent":count/len(df)*100})
pd.DataFrame(outlier_rows).to_csv(RESULTS / "iqr_outlier_summary.csv", index=False)

# Correlation heatmap for the two substantive measures only.
fig, ax = plt.subplots(figsize=(6, 5))
sns.heatmap(df[["tons_2022","value_2022"]].corr(), annot=True, fmt=".2f",
            cmap="coolwarm", vmin=-1, vmax=1, ax=ax)
ax.set_title("Correlation: Freight Tonnage and Value")
fig.tight_layout()
fig.savefig(CHARTS / "06_tonnage_value_correlation.png", dpi=180)
plt.close(fig)

print("Analysis complete. Charts:", len(list(CHARTS.glob("*.png"))))
print("Result tables:", len(list(RESULTS.glob("*.csv"))))
