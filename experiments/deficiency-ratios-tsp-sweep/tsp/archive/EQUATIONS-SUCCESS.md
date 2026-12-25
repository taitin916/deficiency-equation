# Retained success equations — TSP / delivery

Equation form: **goal + inclination + archive policy + deficiency threshold 0.01%**.
Only equation-cases verified at deficiency ≤0.01% enter `success-archive.csv/json`.
All 661 archived successes in this run reached deficiency 0%.

| Use | Retained equation | Archived successes | Median ops / exact |
|---|---|---:|---:|
| Repeated TSP | archive-savings-oropt-once+recognition×20 | 59 | 0.001110 |
| Repeated TSP, every case | archive-exact-once+recognition×20 | 64 | 0.050272 |
| Single TSP, balanced | savings+2opt+oropt | 59/64 | 0.016754 |
| Single TSP, most heuristic successes | far-insertion+2opt+oropt | 61/64 | 0.093747 |
| Single TSP, all sampled cases | multistart-nearest+2opt+oropt | 64/64 | 0.411684 |
| Delivery time | savings+2opt+oropt | 16/16 | 0.022396 |
| Capacitated delivery | savings-routes+2opt+oropt | 11/16 | 0.001591 |
| Repeated capacitated delivery | archive-savings-routes-once+recognition×20 | 11 | 0.000209 |

New successful cases are appended to the success archive by rerunning
`experiments/run_experiment.py` after adding instances or equations; failed
cases go only to the failure archive.
