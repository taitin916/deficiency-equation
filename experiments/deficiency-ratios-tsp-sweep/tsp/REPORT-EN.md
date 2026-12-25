# TSP / delivery — deficiency 0.01% comparison report

**Ali Sheikh — co-authored Humanity**

## Result first

Across **896 exact-verified equation-cases**, **661** reached deficiency at most **0.01%** and **235** did not. Every one of the 661 successes reached the exact optimum itself: deficiency **0%**, efficiency **100%**. No case landed in the narrow band above zero and at most 0.01%.

| Tier | Equation-cases | Success ≤0.01% | Success rate |
|---|---:|---:|---:|
| TSP distance, n=10/12 | 768 | 566 | 73.70% |
| Delivery time, n=10 | 48 | 47 | 97.92% |
| Capacitated delivery, n=10 | 80 | 48 | 60.00% |
| **Total** | **896** | **661** | **73.77%** |

The graph is `experiments/comparison-graph.png` (also PDF): success rate by equation, median and worst deficiency, effort against deficiency, and success by instance family.

## Definition used

For every case the optimum was computed exactly — Held–Karp for TSP and the time goal, subset-route dynamic programming plus set partition for capacitated delivery.

\[
\text{deficiency \%}=100\times\frac{\text{cost}-\text{optimum}}{\text{optimum}},\qquad
\text{efficiency \%}=100-\text{deficiency \%}.
\]

Success means deficiency ≤ 0.01%, equivalently efficiency ≥ 99.99%. An equation here is the full declared form: **goal + inclination + archive policy + deficiency threshold**. Successful equation-cases are kept separately in `archive/SUCCESS-ARCHIVE.md` with full records in CSV/JSON; failed cases are kept in `archive/FAILURE-ARCHIVE.md` with their own CSV/JSON.

Instances: uniform, clustered, corridor and grid families, seed 20261222. TSP distance used 64 instances (4 families × n=10/12 × 8 repetitions). Delivery time and capacitated delivery each used 16 instances (4 families × 4 repetitions, n=10). One operation is one candidate move, comparison, or exact-DP transition, as declared in the script. Archive equations cover 20 presentations; their operations ratio is against resolving exactly at all 20 presentations.

## TSP distance comparison

| Equation | Success | Median deficiency % | Max deficiency % | Median ops / exact |
|---|---:|---:|---:|---:|
| multistart-nearest+2opt+oropt | 64/64 | 0 | 0 | 0.411684 |
| archive-exact-once+recognition×20 | 64/64 | 0 | 0 | 0.050272 |
| far-insertion+2opt+oropt | 61/64 | 0 | 5.260973 | 0.093747 |
| nearest+2opt+oropt | 60/64 | 0 | 3.650828 | 0.032449 |
| savings+2opt+oropt+3opt | 60/64 | 0 | 1.213701 | 0.046377 |
| savings+2opt+oropt | 59/64 | 0 | 1.213701 | 0.016754 |
| archive-savings-oropt-once+recognition×20 | 59/64 | 0 | 1.213701 | 0.001110 |
| cheap-insertion+2opt+oropt | 58/64 | 0 | 6.058367 | 0.029360 |
| savings+2opt | 32/64 | 0.008257 | 6.279144 | 0.002379 |
| nearest+2opt | 22/64 | 1.018892 | 10.396182 | 0.003241 |
| cheap-insertion+2opt | 22/64 | 1.055712 | 9.022389 | 0.007418 |
| far-insertion+2opt | 5/64 | 7.197197 | 38.058644 | 0.012813 |

Comparison reading:

- **Or-opt is the step that moves equations into the success archive.** Every construction with 2-opt alone succeeded at most half the time; adding Or-opt raised the same constructions to 58–61 successes out of 64.
- **Savings+2opt+Or-opt is the balanced retained equation:** 59/64 successes at a median 0.016754 of exact operations. Adding 3-opt bought one more success (60/64) at about 2.8 times that median operations ratio, with the same worst deficiency.
- **Far-insertion+2opt+Or-opt bought the most heuristic successes** (61/64), at a median operations ratio about 5.6 times savings+Or-opt.
- **Multi-start nearest reached the optimum in all 64 cases**, at a median 0.411684 of exact operations — success bought with effort.
- **Archive recognition preserved the first result exactly.** Archive-savings kept the same 59 successes over 20 presentations; archive-exact kept 64/64. Their total operations ratios against exact resolving at every presentation were 0.001110 and 0.050272 respectively.
- Grid instances were the hardest family across equations (67.7% success overall), against clustered 77.1%, corridor 76.6% and uniform 73.4%. Success fell from 79.9% at n=10 to 67.4% at n=12.

## Delivery comparison

### Time goal

| Equation | Success | Max deficiency % | Median ops / exact |
|---|---:|---:|---:|
| savings+2opt+oropt | 16/16 | 0 | 0.022396 |
| cheap-insertion+2opt+oropt | 16/16 | 0 | 0.050000 |
| nearest+2opt+oropt | 15/16 | 3.674999 | 0.043273 |

Savings+2opt+Or-opt is retained for the time goal: all 16 exact successes at the lowest median operations ratio of the three.

### Capacitated delivery

| Equation | Success | Median deficiency % | Max deficiency % | Median ops / exact |
|---|---:|---:|---:|---:|
| savings-routes+2opt+oropt | 11/16 | 0 | 8.682862 | 0.001591 |
| archive-savings-routes-once+recognition×20 | 11/16 | 0 | 8.682862 | 0.000209 |
| nearest-giant+2opt+oropt+split | 9/16 | 0 | 6.281767 | 0.012823 |
| multistart-nearest-giant+split | 9/16 | 0 | 6.281767 | 0.203522 |
| savings-giant+2opt+oropt+split | 8/16 | 0.308181 | 6.281767 | 0.006871 |

Building capacity-feasible savings routes directly beat building one giant tour and splitting it: 11/16 against 8–9/16, at the lowest operations ratio. Multi-start bought no additional success over single nearest here, at about 16 times its median operations ratio. The archive form preserved the same 11 successes over 20 presentations.

## Failure archive reading

The 235 failed cases have median deficiency **2.5487%**. Only 8 failures were within 0.1%, 60 within 1%, and 72 above 5%. The boundary at 0.01% therefore separated exact arrival from clear misses in this benchmark; near-boundary cases were rare.

## Retained equations

1. **Repeated TSP:** archive-savings-oropt-once+recognition — 59 archived successes; archive-exact-once+recognition when every archived case must succeed.
2. **Single TSP, balanced:** savings+2opt+oropt — 59/64 at median ops ratio 0.016754.
3. **Single TSP, most heuristic successes:** far-insertion+2opt+oropt — 61/64.
4. **Single TSP, all sampled cases:** multistart-nearest+2opt+oropt — 64/64, at the highest heuristic effort.
5. **Delivery time:** savings+2opt+oropt — 16/16.
6. **Capacitated delivery:** savings-routes+2opt+oropt — 11/16; its archive form for repeated days.

Rerun everything with one command: `python3 experiments/run_experiment.py`. It regenerates `results.json`, `results.csv`, both archives' CSV/JSON records, and the comparison graph.

الأطروحة مبنية بناءا على مصادر متعددة من معرفة الانسانية جمعا..
