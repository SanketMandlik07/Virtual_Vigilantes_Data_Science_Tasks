# YuvaIntern – Week 5 Logistics Simulation

## Project
**Simulation and Scenario Analysis for Logistics Operations**  
Monte Carlo simulation for logistics route planning using selected FAF6 freight-flow routes.

## Contents
- `Week5_Logistics_Simulation.ipynb` – Jupyter notebook with data validation, top-20 route selection, scenario simulation, statistical comparison, charts, and CSV exports.
- `Week5_Logistics_Simulation_Report.docx` – downloadable report is supplied with this project separately; populate the results section after running the notebook.

## Dataset
The notebook uses the cleaned BTS Freight Analysis Framework (FAF6) state-level 2022 freight-flow dataset, expected as `FAF6_Cleaned.csv`. The dataset is not committed because of its size and source/distribution considerations. Place it in the notebook's working directory or one of the relative locations checked in the notebook.

## Run
1. Install the packages listed in the first notebook cell.
2. Place `FAF6_Cleaned.csv` in a supported location.
3. Run the notebook cells from top to bottom.
4. Review the exported tables and charts in the `output/` directory.
5. Replace report placeholders with the actual outputs from your run.

## Scenarios
- Baseline
- High Demand
- Traffic Congestion
- Vehicle Shortage
- Improved Operations

The notebook is designed for 1,000 replications per scenario (5,000 total simulated operating-day records).

## Important interpretation limits
FAF6 contains aggregated freight-flow observations, not parcel-level shipment counts, daily schedules, real travel times, vehicle capacities, or actual carrier costs. Daily shipment units and operational parameters in this project are synthetic planning assumptions. The 12-hour delay threshold is a simplified proxy, not a validated on-time-delivery service level. Do not present simulated values as actual company performance or guaranteed savings.

## Author
Sanket Mandlik – T.Y. B.Sc. Computer Science
