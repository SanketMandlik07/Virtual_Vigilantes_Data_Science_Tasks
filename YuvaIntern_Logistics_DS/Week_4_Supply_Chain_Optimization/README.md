# Week 4 – Supply Chain Optimization

YuvaIntern | Logistics Data Science Analyst Internship

## Project overview
This project demonstrates freight allocation optimization using FAF6 State-Level 2022 freight-flow data and linear programming. It aggregates freight volume by origin/destination state, selects the 20 highest-volume routes, and allocates full selected demand across three hypothetical transportation alternatives.

## Files
- `Week4_Supply_Chain_Optimization.py` – reproducible Python implementation.
- `README.md` – project description, assumptions, and limitations.

The Jupyter notebook and Word report are provided separately with the project submission materials.

## Method
- Data preparation with Pandas and NumPy.
- Top-20 origin/destination route aggregation.
- Linear programming with `scipy.optimize.linprog` (HiGHS).
- Full-demand equality constraints and route-level option capacity bounds.
- Baseline comparison against an all-Standard allocation.

## Scenario assumptions
The FAF6 data does not contain carrier rates or vehicle capacities. The model therefore uses explicitly simulated assumptions:
- A reproducible base cost per ton (random seed 42; integer range 20–50).
- Cost multipliers: Low_Cost 0.80, Standard 1.00, Premium 1.25.
- Capacity multipliers: Low_Cost 0.30, Standard 0.50, Premium 0.40 of each route's demand.

These alternatives are abstract planning scenarios, not verified FAF6 modes or real carrier services.

## Results recorded in the submitted notebook
- 20 selected routes.
- Approximately 1,427,197.49 tons selected demand.
- 100% of selected demand allocated.
- Approximately 1.00% modeled cost reduction versus the all-Standard baseline.

The result is scenario-dependent and is not evidence of actual operational savings.

## Run
1. Install dependencies: `pip install pandas numpy scipy matplotlib seaborn`.
2. Place `FAF6_Cleaned.csv` in the working directory.
3. Run the Python script or the accompanying Jupyter notebook.

## Limitations
The model does not include actual carrier rates, route distance, shared fleet constraints, warehouses, fuel, tolls, emissions, or delivery windows. Validate with operational data before making business decisions.

Author: Sanket Sachin Mandlik
