# Week 5 – Simulation and Scenario Analysis for Logistics Operations

## Executive summary
This project designs a scenario-based simulation of freight operations across selected high-volume origin–destination routes. The cleaned FAF6 dataset identifies the routes and provides relative freight-volume weights. Since FAF6 does not provide shipment-level schedules, vehicle availability, route travel times, or actual operating costs, those operational inputs are explicitly hypothetical.

## Objectives
- Identify the 20 highest-volume inter-state origin–destination flows.
- Convert route freight-volume shares into a hypothetical daily shipment-demand index.
- Define synthetic travel-time, vehicle-capacity, and vehicle-cost inputs.
- Compare five scenarios through randomized Monte Carlo replications.
- Analyze demand, completed units, service level, cost, travel time, and delayed units.

## Data and preparation
The notebook expects `dms_origst`, `dms_destst`, `dms_mode`, `tons_2022`, and `value_2022`. It aggregates positive freight tonnage by origin–destination pair, excludes same-state pairs, ranks routes by total tonnage, and selects the top 20.

FAF6 is aggregate freight data. The scaled daily shipment units used in the simulation are hypothetical and must not be described as observed shipment counts.

## Scenario design
| Scenario | Demand factor | Traffic factor | Vehicle factor | Efficiency factor |
|---|---:|---:|---:|---:|
| Baseline | 1.00 | 1.00 | 1.00 | 1.00 |
| High Demand | 1.30 | 1.00 | 1.00 | 1.00 |
| Traffic Congestion | 1.00 | 1.40 | 1.00 | 1.00 |
| Vehicle Shortage | 1.00 | 1.00 | 0.70 | 1.00 |
| Improved Operations | 1.00 | 0.85 | 1.15 | 1.10 |

The simulation uses 1,000 replications per scenario. Route travel times, vehicle capacities, costs, and operational factors are synthetic assumptions.

## Performance measures
- Total demand and completed shipment units.
- Unserved shipment units.
- Service level = completed units / total demand × 100.
- Simulated operating cost.
- Shipment-weighted average travel time.
- Delayed units, defined by a simplified travel-time threshold of 12 hours.

## Results and discussion
**Complete this section after executing the notebook.** Insert the scenario summary table, charts, and Welch t-test result. Do not invent results. Compare service level, cost, and travel-time trade-offs and explain which scenarios perform best on each measure.

## Recommendations
1. Replace synthetic assumptions with carrier-specific operating data before operational use.
2. Stress-test high-demand and vehicle-shortage scenarios to understand capacity risk.
3. Compare cost and service level together rather than optimizing cost alone.
4. Run sensitivity analysis across demand, capacity, travel-time, and cost assumptions.
5. Collect actual shipment counts, route travel times, vehicle capacities, and on-time delivery data for calibration.

## Limitations
- FAF6 is aggregated freight-flow data, not shipment-level dispatch data.
- Daily shipment units, vehicle capacities, travel times, vehicle costs, traffic multipliers, and efficiency factors are synthetic.
- The 12-hour delay threshold is a simplified proxy, not a validated delivery promise.
- The model does not represent road networks, driver hours, time windows, multi-stop routing, or inventory.
- Results depend on the model assumptions and random seed and should not be treated as real-world measurements.

## Conclusion
The notebook provides an educational framework for comparing how demand, congestion, vehicle availability, and efficiency affect simulated logistics performance. Findings are scenario-based planning estimates, not actual carrier performance or guaranteed savings.
