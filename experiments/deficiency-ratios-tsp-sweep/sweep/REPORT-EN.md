# Deficiency-ratio sweep — comparison report

Targeted deficiency ratios in every experiment: **0, 0.01, 0.1, 1, 5, 10, 25, 50, 67, 90%**, across SAT, UNSAT, TSP, knapsack, subset-sum, graph colouring, exact cover, and Sudoku. Total recorded cases: **7308**. Success at a threshold means the case deficiency is at or below that threshold.

## Definitions used per problem
- SAT/UNSAT, colouring, exact cover, Sudoku (decision): bounded effort deficiency `1 − reference_ops/ops` for a correct verdict; a wrong/incomplete verdict is 100%.
- TSP, knapsack, subset-sum (optimisation): value deficiency, the percentage gap from the exact optimum.
- Cases are the recorded cases from today's earlier sessions (sources named per row in `data/cases.csv`); the sweep re-targets every case at each ratio. Effort is the declared operation count, not wall-clock.

## Results — success cases (rate) at each targeted ratio
| problem | cases | ≤0% | ≤0.01% | ≤0.1% | ≤1% | ≤5% | ≤10% | ≤25% | ≤50% | ≤67% | ≤90% |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| SAT | 840 | 365 (43.5%) | 365 (43.5%) | 365 (43.5%) | 366 (43.6%) | 380 (45.2%) | 407 (48.5%) | 477 (56.8%) | 578 (68.8%) | 650 (77.4%) | 761 (90.6%) |
| UNSAT | 732 | 294 (40.2%) | 294 (40.2%) | 294 (40.2%) | 295 (40.3%) | 304 (41.5%) | 329 (44.9%) | 360 (49.2%) | 399 (54.5%) | 462 (63.1%) | 675 (92.2%) |
| TSP | 896 | 661 (73.8%) | 661 (73.8%) | 669 (74.7%) | 721 (80.5%) | 824 (92.0%) | 874 (97.5%) | 895 (99.9%) | 896 (100.0%) | 896 (100.0%) | 896 (100.0%) |
| knapsack | 2700 | 2162 (80.1%) | 2162 (80.1%) | 2223 (82.3%) | 2362 (87.5%) | 2427 (89.9%) | 2535 (93.9%) | 2699 (100.0%) | 2700 (100.0%) | 2700 (100.0%) | 2700 (100.0%) |
| subset-sum | 1180 | 735 (62.3%) | 747 (63.3%) | 947 (80.3%) | 1171 (99.2%) | 1180 (100.0%) | 1180 (100.0%) | 1180 (100.0%) | 1180 (100.0%) | 1180 (100.0%) | 1180 (100.0%) |
| colouring | 320 | 81 (25.3%) | 81 (25.3%) | 81 (25.3%) | 86 (26.9%) | 95 (29.7%) | 97 (30.3%) | 105 (32.8%) | 130 (40.6%) | 164 (51.2%) | 192 (60.0%) |
| exact-cover | 320 | 102 (31.9%) | 102 (31.9%) | 103 (32.2%) | 103 (32.2%) | 103 (32.2%) | 103 (32.2%) | 106 (33.1%) | 112 (35.0%) | 125 (39.1%) | 164 (51.2%) |
| sudoku | 320 | 80 (25.0%) | 80 (25.0%) | 80 (25.0%) | 80 (25.0%) | 81 (25.3%) | 81 (25.3%) | 81 (25.3%) | 83 (25.9%) | 96 (30.0%) | 134 (41.9%) |

## Retained equations per ratio
An equation is retained at a ratio when at least half its cases succeed there.
- ≤0%: 100 retained equations (≥50% of their cases succeed)
- ≤0.01%: 100 retained equations (≥50% of their cases succeed)
- ≤0.1%: 102 retained equations (≥50% of their cases succeed)
- ≤1%: 104 retained equations (≥50% of their cases succeed)
- ≤5%: 107 retained equations (≥50% of their cases succeed)
- ≤10%: 114 retained equations (≥50% of their cases succeed)
- ≤25%: 125 retained equations (≥50% of their cases succeed)
- ≤50%: 139 retained equations (≥50% of their cases succeed)
- ≤67%: 158 retained equations (≥50% of their cases succeed)
- ≤90%: 192 retained equations (≥50% of their cases succeed)

## Reading the sweep
- Optimisation problems saturate early: subset-sum reaches 100% at ≤5%, TSP and knapsack at ≤50%.
- Decision problems move slowly until large ratios: even at ≤67%, Sudoku is 30.0%, exact cover 39.1%, colouring 51.3%, UNSAT 63.1%, SAT 77.4%; at ≤90% SAT/UNSAT exceed 90% while Sudoku remains 41.9%.
- The strict end (0–0.1%) barely separates from exact: most strict successes are exact-zero cases.

Graphs: `figures/success-rate-by-threshold.png`, `figures/heatmap-problem-threshold.png`. Full case register: `data/cases.csv`. Success/failure archives per ratio: `archive/success-archive.csv`, `archive/failure-archive.csv`. Rerun: `python3 experiments/run_sweep.py`.

Sources are multiple sources from the knowledge of humanity as a whole.
