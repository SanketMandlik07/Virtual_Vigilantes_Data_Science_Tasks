"""Week 4 - Supply Chain Optimization
Scenario-based freight allocation using FAF6 and SciPy linear programming.

Important: costs and capacities are simulated assumptions, not real carrier data.
"""
import os
import numpy as np
import pandas as pd
from scipy.optimize import linprog

INPUT = "FAF6_Cleaned.csv"
OUT = "Week4_Results"
os.makedirs(OUT, exist_ok=True)

required = ["dms_origst", "dms_destst", "dms_mode", "tons_2022", "value_2022"]
df = pd.read_csv(INPUT)
missing = [c for c in required if c not in df.columns]
if missing:
    raise ValueError(f"Missing required columns: {missing}")

clean = df[required].copy()
for col in required:
    clean[col] = pd.to_numeric(clean[col], errors="coerce")
clean = clean.dropna()
clean = clean[(clean.tons_2022 > 0) & (clean.dms_origst != clean.dms_destst)]

mode_summary = (clean.groupby("dms_mode")
    .agg(total_tons=("tons_2022", "sum"),
         number_of_records=("tons_2022", "count"),
         total_freight_value=("value_2022", "sum"))
    .reset_index().sort_values("total_tons", ascending=False))
mode_summary.to_csv(f"{OUT}/transportation_mode_summary.csv", index=False)

routes_all = (clean.groupby(["dms_origst", "dms_destst"])
    .agg(demand_tons=("tons_2022", "sum"),
         freight_value=("value_2022", "sum"))
    .reset_index().sort_values("demand_tons", ascending=False))
routes = routes_all.head(20).reset_index(drop=True)
routes_all.to_csv(f"{OUT}/all_route_summary.csv", index=False)
routes.to_csv(f"{OUT}/top_20_routes.csv", index=False)

np.random.seed(42)
routes["estimated_cost_per_ton"] = np.random.randint(20, 51, size=len(routes))
routes["estimated_total_cost"] = routes.demand_tons * routes.estimated_cost_per_ton
routes.to_csv(f"{OUT}/optimization_dataset.csv", index=False)

options = ["Low_Cost", "Standard", "Premium"]
cost_mult = {"Low_Cost": 0.80, "Standard": 1.00, "Premium": 1.25}
cap_mult = {"Low_Cost": 0.30, "Standard": 0.50, "Premium": 0.40}
n = len(routes)

c = np.concatenate([
    routes.estimated_cost_per_ton.to_numpy(float) * cost_mult[o]
    for o in options
])
A_eq = np.zeros((n, n * len(options)))
for j in range(len(options)):
    A_eq[:, j*n:(j+1)*n] = np.eye(n)
b_eq = routes.demand_tons.to_numpy(float)

bounds = []
for option in options:
    for i in range(n):
        bounds.append((0, float(routes.loc[i, "demand_tons"] * cap_mult[option])))

solution = linprog(c=c, A_eq=A_eq, b_eq=b_eq, bounds=bounds, method="highs")
if not solution.success:
    raise RuntimeError(solution.message)

alloc = pd.DataFrame({
    "route_origin": np.tile(routes.dms_origst.to_numpy(), len(options)),
    "route_destination": np.tile(routes.dms_destst.to_numpy(), len(options)),
    "transport_option": np.repeat(options, n),
    "allocated_tons": solution.x,
})
alloc["estimated_cost_per_ton"] = np.concatenate([
    routes.estimated_cost_per_ton.to_numpy(float) * cost_mult[o]
    for o in options
])
alloc["estimated_transport_cost"] = alloc.allocated_tons * alloc.estimated_cost_per_ton
alloc = alloc[alloc.allocated_tons > 1e-6].copy()
alloc.to_csv(f"{OUT}/full_demand_allocation.csv", index=False)

option_summary = (alloc.groupby("transport_option")
    .agg(allocated_tons=("allocated_tons", "sum"),
         estimated_cost=("estimated_transport_cost", "sum"))
    .reset_index())
option_summary["share_of_transport"] = option_summary.allocated_tons / alloc.allocated_tons.sum() * 100
option_summary.to_csv(f"{OUT}/transport_option_summary.csv", index=False)

route_alloc = (alloc.pivot_table(
    index=["route_origin", "route_destination"],
    columns="transport_option", values="allocated_tons",
    aggfunc="sum", fill_value=0)
    .reindex(columns=options, fill_value=0).reset_index())
route_alloc = route_alloc.merge(
    routes[["dms_origst", "dms_destst", "demand_tons"]],
    left_on=["route_origin", "route_destination"],
    right_on=["dms_origst", "dms_destst"], how="left")
route_alloc["total_allocated_tons"] = route_alloc[options].sum(axis=1)
route_alloc["unallocated_tons"] = route_alloc.demand_tons - route_alloc.total_allocated_tons
route_alloc.to_csv(f"{OUT}/route_level_allocation.csv", index=False)

total_demand = float(routes.demand_tons.sum())
total_allocated = float(alloc.allocated_tons.sum())
standard_cost = float((routes.demand_tons * routes.estimated_cost_per_ton).sum())
optimized_cost = float(solution.fun)
savings = standard_cost - optimized_cost
savings_pct = savings / standard_cost * 100 if standard_cost else 0.0
service = total_allocated / total_demand * 100 if total_demand else 0.0

assert np.allclose(route_alloc.demand_tons, route_alloc.total_allocated_tons, rtol=1e-7, atol=1e-5)
assert np.isclose(alloc.estimated_transport_cost.sum(), solution.fun, rtol=1e-7, atol=1e-5)

summary = pd.DataFrame({
    "Metric": ["Selected routes", "Total freight demand (tons)",
               "Total freight allocated (tons)", "Service level (%)",
               "Standard plan estimated cost", "Optimized estimated cost",
               "Estimated cost difference", "Estimated cost reduction (%)"],
    "Value": [n, total_demand, total_allocated, service,
              standard_cost, optimized_cost, savings, savings_pct]
})
summary.to_csv(f"{OUT}/final_optimization_summary.csv", index=False)

print("Optimization:", solution.message)
print(summary.to_string(index=False))
print("All selected route demand allocated; capacity and objective checks passed.")
