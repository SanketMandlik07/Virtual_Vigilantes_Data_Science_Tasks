# Week 5 – Logistics Simulation

## Project overview
This project simulates logistics operations under five scenarios to compare demand, completed shipments, service level, operating cost, travel time, and delayed shipments.

## Scenarios
- Baseline
- High Demand
- Improved Operations
- Traffic Congestion
- Vehicle Shortage

## Results from the executed notebook
| Scenario | Avg. demand | Avg. completed | Service level | Avg. cost | Avg. travel time (h) | Avg. delayed |
|---|---:|---:|---:|---:|---:|---:|
| Baseline | 1000.79 | 1000.79 | 100.00% | 9476.87 | 10.67 | 396.99 |
| High Demand | 1302.54 | 1302.54 | 100.00% | 11901.75 | 10.68 | 518.26 |
| Improved Operations | 1001.48 | 1001.48 | 100.00% | 9740.39 | 9.07 | 256.46 |
| Traffic Congestion | 1001.53 | 1001.53 | 100.00% | 9473.53 | 14.95 | 611.24 |
| Vehicle Shortage | 1000.82 | 915.91 | 91.51% | 7623.22 | 10.62 | 364.38 |

## Key observations
- Vehicle shortage produced the lowest service level (91.51%), with about 84.91 demand units unserved per simulation replication on average.
- Traffic congestion had the highest average travel time (14.95 hours) and delayed-shipment proxy (611.24).
- Improved operations had the lowest average travel time (9.07 hours) and delayed-shipment proxy (256.46).
- High demand increased average simulated cost compared with baseline.

## Method and limitations
The simulation uses synthetic operational assumptions for route travel times, vehicle capacity, and costs. The FAF6 freight-flow source is aggregate freight data; it is not shipment-level daily operational data. The delayed-shipment metric is a proxy based on travel time exceeding 12 hours, not observed carrier on-time performance. Results are scenario-model outputs, not measured real-world performance.

## How to use
Open the Jupyter notebook in this folder and run its cells from top to bottom. Ensure the required Python packages (pandas, numpy, matplotlib, seaborn, scipy) are installed and update any dataset path to match your local folder structure.
