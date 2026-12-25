#!/usr/bin/env python3
"""TSP/delivery deficiency-0.01% success/failure archive experiment.

Success is exact-verified: deficiency = 100*(cost-optimum)/optimum <= 0.01,
i.e. efficiency >= 99.99%.  Every equation-case pair is archived as success
or failure.  Deterministic; writes results, archives and graph beside itself
and in ../archive.
"""
import csv, hashlib, json, math, os, random, statistics
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
ARCHIVE = os.path.join(ROOT, "archive")
SEED = 20261222
THRESHOLD = 0.01  # percent

# ---------------- instances ----------------

def make_instance(rng, family, n):
    depot = (50.0, 50.0)
    if family == "uniform":
        pts = [(rng.uniform(0, 100), rng.uniform(0, 100)) for _ in range(n)]
    elif family == "clustered":
        centers = [(rng.uniform(10, 90), rng.uniform(10, 90)) for _ in range(3)]
        pts = []
        for i in range(n):
            cx, cy = centers[i % 3]
            pts.append((min(100, max(0, rng.gauss(cx, 7))),
                        min(100, max(0, rng.gauss(cy, 7)))))
    elif family == "corridor":
        pts = []
        for i in range(n):
            x = 5 + 90 * i / max(1, n - 1) + rng.gauss(0, 3)
            y = 50 + 28 * math.sin(i / 2.1) + rng.gauss(0, 5)
            pts.append((min(100, max(0, x)), min(100, max(0, y))))
    elif family == "grid":
        side = math.ceil(math.sqrt(n)); pts = []
        for i in range(n):
            x = 15 + 70 * (i % side) / max(1, side - 1) + rng.gauss(0, 2)
            y = 15 + 70 * (i // side) / max(1, side - 1) + rng.gauss(0, 2)
            pts.append((x, y))
    demands = [rng.randint(1, 9) for _ in range(n)]
    deadlines = [rng.uniform(9 * n, 26 * n) for _ in range(n)]
    service = [rng.uniform(2, 8) for _ in range(n)]
    return {"family": family, "n": n, "depot": depot, "pts": pts,
            "demands": demands, "deadlines": deadlines, "service": service}

def fingerprint(inst, goal):
    items = sorted((round(x, 3), round(y, 3), d, round(dl, 1))
                   for (x, y), d, dl in zip(inst["pts"], inst["demands"], inst["deadlines"]))
    return hashlib.sha256(json.dumps([items, goal]).encode()).hexdigest()[:16]

def cost_matrix(inst, goal):
    nodes = [inst["depot"]] + inst["pts"]; m = len(nodes)
    C = [[0.0] * m for _ in range(m)]
    for i in range(m):
        for j in range(m):
            if i == j: continue
            d = math.hypot(nodes[i][0] - nodes[j][0], nodes[i][1] - nodes[j][1])
            if goal == "distance":
                C[i][j] = d
            elif goal == "time":
                cx = (nodes[i][0] + nodes[j][0]) / 2 - 50
                cy = (nodes[i][1] + nodes[j][1]) / 2 - 50
                speed = 0.55 + 0.011 * math.hypot(cx, cy)
                C[i][j] = d / speed + (inst["service"][j - 1] if j else 0.0)
    return C

def tour_cost(C, tour):
    if not tour: return 0.0
    return C[0][tour[0]] + sum(C[a][b] for a, b in zip(tour, tour[1:])) + C[tour[-1]][0]

# ---------------- exact solvers ----------------

def exact_tsp(C):
    n = len(C) - 1; INF = float("inf")
    dp = [INF] * ((1 << n) * n); parent = [-1] * ((1 << n) * n); ops = 0
    for j in range(n): dp[(1 << j) * n + j] = C[0][j + 1]
    for mask in range(1 << n):
        for j in range(n):
            if not (mask >> j) & 1: continue
            cur = dp[mask * n + j]
            if cur == INF: continue
            for k in range(n):
                if (mask >> k) & 1: continue
                ops += 1; idx = (mask | (1 << k)) * n + k
                v = cur + C[j + 1][k + 1]
                if v < dp[idx]: dp[idx] = v; parent[idx] = j
    full = (1 << n) - 1
    last = min(range(n), key=lambda j: dp[full * n + j] + C[j + 1][0])
    best = dp[full * n + last] + C[last + 1][0]
    tour, mask, j = [], full, last
    while j != -1:
        tour.append(j + 1); pj = parent[mask * n + j]; mask ^= 1 << j; j = pj
    return list(reversed(tour)), best, ops

def exact_vrp(inst, C, capacity):
    """Exact capacitated delivery optimum by subset route DP + set partition."""
    n = inst["n"]; INF = float("inf"); ops = 0
    dp = [INF] * ((1 << n) * n)
    for j in range(n): dp[(1 << j) * n + j] = C[0][j + 1]
    for mask in range(1 << n):
        for j in range(n):
            if not (mask >> j) & 1: continue
            cur = dp[mask * n + j]
            if cur == INF: continue
            for k in range(n):
                if (mask >> k) & 1: continue
                ops += 1; idx = (mask | (1 << k)) * n + k
                v = cur + C[j + 1][k + 1]
                if v < dp[idx]: dp[idx] = v
    route_cost = [INF] * (1 << n); route_cost[0] = 0.0
    demand = [0] * (1 << n)
    for mask in range(1, 1 << n):
        lsb = mask & -mask; bit = lsb.bit_length() - 1
        demand[mask] = demand[mask ^ lsb] + inst["demands"][bit]
        if demand[mask] <= capacity:
            route_cost[mask] = min(dp[mask * n + j] + C[j + 1][0]
                                   for j in range(n) if (mask >> j) & 1)
    part = [INF] * (1 << n); part[0] = 0.0
    for mask in range(1 << n):
        if part[mask] == INF: continue
        remaining = ((1 << n) - 1) ^ mask
        sub = remaining
        while sub:
            ops += 1
            if route_cost[sub] < INF:
                part[mask | sub] = min(part[mask | sub], part[mask] + route_cost[sub])
            sub = (sub - 1) & remaining
    return part[(1 << n) - 1], ops

# ---------------- constructions (inclinations) ----------------

def nearest(C, start=0):
    unvisited = set(range(1, len(C))); tour = []; cur = start; ops = 0
    if start:
        tour = [start]; unvisited.remove(start)
    while unvisited:
        nxt = min(unvisited, key=lambda j: (C[cur][j], j)); ops += len(unvisited)
        tour.append(nxt); unvisited.remove(nxt); cur = nxt
    return tour, ops

def insertion(C, mode):
    unvisited = set(range(1, len(C)))
    first = (max if mode == "far" else min)(unvisited, key=lambda j: C[0][j])
    tour = [first]; unvisited.remove(first); ops = 0
    while unvisited:
        best = None
        for j in unvisited:
            for i in range(len(tour) + 1):
                a = 0 if i == 0 else tour[i - 1]
                b = 0 if i == len(tour) else tour[i]
                delta = C[a][j] + C[j][b] - C[a][b]; ops += 1
                key = delta if mode == "cheap" else -delta
                if best is None or key < best[0]: best = (key, j, i)
        _, j, i = best; tour.insert(i, j); unvisited.remove(j)
    return tour, ops

def savings_pairs(C):
    n = len(C) - 1; pairs = []
    for i in range(1, n + 1):
        for j in range(i + 1, n + 1):
            pairs.append((-(C[0][i] + C[0][j] - C[i][j]), i, j))
    pairs.sort(); return pairs

def savings_tour(C):
    n = len(C) - 1; pairs = savings_pairs(C)
    routes = [[i] for i in range(1, n + 1)]
    def find(x):
        for idx, r in enumerate(routes):
            if x in r: return idx
    for _, i, j in pairs:
        a, b = find(i), find(j)
        if a == b: continue
        ra, rb = routes[a], routes[b]
        if i not in (ra[0], ra[-1]) or j not in (rb[0], rb[-1]): continue
        if ra[-1] != i: ra = ra[::-1]
        if rb[0] != j: rb = rb[::-1]
        routes[a] = ra + rb; routes.pop(b)
    return routes[0], len(pairs)

def savings_routes(inst, C, capacity):
    n = inst["n"]; pairs = savings_pairs(C)
    routes = [[i] for i in range(1, n + 1)]
    loads = list(inst["demands"])
    def find(x):
        for idx, r in enumerate(routes):
            if x in r: return idx
    for _, i, j in pairs:
        a, b = find(i), find(j)
        if a == b or loads[a] + loads[b] > capacity: continue
        ra, rb = routes[a], routes[b]
        if i not in (ra[0], ra[-1]) or j not in (rb[0], rb[-1]): continue
        if ra[-1] != i: ra = ra[::-1]
        if rb[0] != j: rb = rb[::-1]
        routes[a] = ra + rb; loads[a] += loads[b]
        routes.pop(b); loads.pop(b)
    return routes, len(pairs)

# ---------------- local improvement ----------------

def local_search(C, tour, or_opt=False, three_opt=False):
    """Best-improvement 2-opt (+ Or-opt, + segment 3-opt).  One operation =
    one candidate move evaluated."""
    tour = tour[:]; ops = 0
    while True:
        base = tour_cost(C, tour); best_cost, best_tour = base, None
        L = len(tour)
        for i in range(L - 1):
            for k in range(i + 2, L):
                if i == 0 and k == L - 1: continue
                cand = tour[:i] + tour[i:k + 1][::-1] + tour[k + 1:]
                ops += 1; c = tour_cost(C, cand)
                if c < best_cost - 1e-9: best_cost, best_tour = c, cand
        if or_opt:
            for seg_len in (1, 2, 3):
                for i in range(L - seg_len + 1):
                    seg = tour[i:i + seg_len]; rest = tour[:i] + tour[i + seg_len:]
                    for seg2 in (seg, seg[::-1]):
                        for j in range(len(rest) + 1):
                            if j == i: continue
                            cand = rest[:j] + seg2 + rest[j:]
                            ops += 1; c = tour_cost(C, cand)
                            if c < best_cost - 1e-9: best_cost, best_tour = c, cand
        if three_opt:
            for i in range(L):
                for j in range(i + 1, L):
                    for k in range(j + 1, L):
                        A, B, D, E = tour[:i], tour[i:j], tour[j:k], tour[k:]
                        variants = [A + B[::-1] + D + E, A + B + D[::-1] + E,
                                    A + B[::-1] + D[::-1] + E, A + D + B + E,
                                    A + D[::-1] + B + E, A + D + B[::-1] + E,
                                    A + D[::-1] + B[::-1] + E]
                        for cand in variants:
                            ops += 1; c = tour_cost(C, cand)
                            if c < best_cost - 1e-9: best_cost, best_tour = c, cand
        if best_tour is None:
            return tour, base, ops
        tour = best_tour

def split_routes(inst, C, tour, capacity):
    n = len(tour); INF = float("inf")
    dp = [INF] * (n + 1); dp[0] = 0.0; ops = 0
    for i in range(n):
        if dp[i] == INF: continue
        load = 0
        for j in range(i, n):
            load += inst["demands"][tour[j] - 1]; ops += 1
            if load > capacity: break
            dp[j + 1] = min(dp[j + 1], dp[i] + tour_cost(C, tour[i:j + 1]))
    return dp[n], ops

# ---------------- equations ----------------
# Equation = goal + inclination + archive policy + deficiency threshold.

def tsp_equations(C):
    out = {}
    constructions = {
        "nearest": lambda: nearest(C),
        "savings": lambda: savings_tour(C),
        "cheap-insertion": lambda: insertion(C, "cheap"),
        "far-insertion": lambda: insertion(C, "far"),
    }
    for name, build in constructions.items():
        tour, ops = build()
        t, c, o = local_search(C, tour, or_opt=False)
        out[f"{name}+2opt"] = (c, ops + o)
        tour, ops = build()
        t, c, o = local_search(C, tour, or_opt=True)
        out[f"{name}+2opt+oropt"] = (c, ops + o)
    # multi-start nearest
    best, total = None, 0
    for s in range(len(C)):
        tour, ops = nearest(C, s)
        t, c, o = local_search(C, tour, or_opt=True)
        total += ops + o
        if best is None or c < best: best = c
    out["multistart-nearest+2opt+oropt"] = (best, total)
    tour, ops = savings_tour(C)
    t, c, o = local_search(C, tour, or_opt=True, three_opt=True)
    out["savings+2opt+oropt+3opt"] = (c, ops + o)
    return out

def delivery_equations(inst, C, capacity):
    out = {}
    for name, build in [("nearest", lambda: nearest(C)),
                        ("savings", lambda: savings_tour(C))]:
        tour, ops = build()
        t, c, o = local_search(C, tour, or_opt=True)
        split_cost, split_ops = split_routes(inst, C, t, capacity)
        out[f"{name}-giant+2opt+oropt+split"] = (split_cost, ops + o + split_ops)
    routes, ops = savings_routes(inst, C, capacity)
    total_cost, total_ops = 0.0, ops
    for route in routes:
        if len(route) > 2:
            t, c, o = local_search(C, route, or_opt=True)
            total_cost += c; total_ops += o
        else:
            total_cost += tour_cost(C, route)
    out["savings-routes+2opt+oropt"] = (total_cost, total_ops)
    best, total = None, 0
    for s in range(len(C)):
        tour, ops = nearest(C, s)
        t, c, o = local_search(C, tour, or_opt=True)
        split_cost, split_ops = split_routes(inst, C, t, capacity)
        total += ops + o + split_ops
        if best is None or split_cost < best: best = split_cost
    out["multistart-nearest-giant+split"] = (best, total)
    return out

# ---------------- benchmark ----------------

def add_row(rows, inst, tier, goal, equation, cost, optimum, ops, exact_ops, presentations=1):
    deficiency = 100.0 * (cost - optimum) / optimum
    rows.append({
        "tier": tier, "family": inst["family"], "n": inst["n"], "goal": goal,
        "fingerprint": fingerprint(inst, goal), "equation": equation,
        "presentations": presentations,
        "cost": round(cost, 4), "optimum": round(optimum, 4),
        "deficiency_pct": round(deficiency, 6),
        "efficiency_pct": round(100.0 - deficiency, 6),
        "success_001": deficiency <= THRESHOLD,
        "ops": int(ops), "exact_ops": int(exact_ops),
        # Archive rows cover all presentations, so their exact baseline is
        # resolving exactly at every presentation.
        "ops_ratio_vs_exact": round(ops / (exact_ops * presentations), 6) if exact_ops else None,
    })

def main():
    os.makedirs(ARCHIVE, exist_ok=True)
    rng = random.Random(SEED); rows = []
    families = ["uniform", "clustered", "corridor", "grid"]

    # Tier 1: TSP distance, exact optimum, n=10 and n=12
    for family in families:
        for n in (10, 12):
            for rep in range(8):
                inst = make_instance(rng, family, n)
                C = cost_matrix(inst, "distance")
                _, optimum, exact_ops = exact_tsp(C)
                results = tsp_equations(C)
                for equation, (cost, ops) in results.items():
                    add_row(rows, inst, "tsp-distance-exact", "distance",
                            equation, cost, optimum, ops, exact_ops)
                # archive equations: solve once, recognise 19 repeats (20 total)
                recog = n + 1
                add_row(rows, inst, "tsp-distance-exact", "distance",
                        "archive-exact-once+recognitionx20", optimum, optimum,
                        exact_ops + 19 * recog, exact_ops, presentations=20)
                cost, ops = results["savings+2opt+oropt"]
                add_row(rows, inst, "tsp-distance-exact", "distance",
                        "archive-savings-oropt-once+recognitionx20", cost, optimum,
                        ops + 19 * recog, exact_ops, presentations=20)

    # Tier 2: delivery time goal (asymmetric), exact optimum, n=10
    for family in families:
        for rep in range(4):
            inst = make_instance(rng, family, 10)
            C = cost_matrix(inst, "time")
            _, optimum, exact_ops = exact_tsp(C)
            for equation, (cost, ops) in delivery_time_equations(C).items():
                add_row(rows, inst, "delivery-time-exact", "time",
                        equation, cost, optimum, ops, exact_ops)

    # Tier 3: capacitated delivery, exact VRP optimum, n=10
    for family in families:
        for rep in range(4):
            inst = make_instance(rng, family, 10)
            C = cost_matrix(inst, "distance")
            capacity = max(max(inst["demands"]), int(sum(inst["demands"]) * 0.45))
            optimum, exact_ops = exact_vrp(inst, C, capacity)
            results = delivery_equations(inst, C, capacity)
            for equation, (cost, ops) in results.items():
                add_row(rows, inst, "delivery-capacity-exact", "capacity",
                        equation, cost, optimum, ops, exact_ops)
            cost, ops = results["savings-routes+2opt+oropt"]
            add_row(rows, inst, "delivery-capacity-exact", "capacity",
                    "archive-savings-routes-once+recognitionx20", cost, optimum,
                    ops + 19 * (inst["n"] + 1), exact_ops, presentations=20)

    success = [r for r in rows if r["success_001"]]
    failure = [r for r in rows if not r["success_001"]]

    summary = {}
    by_eq = defaultdict(list)
    for r in rows: by_eq[(r["tier"], r["equation"])].append(r)
    for (tier, equation), group in sorted(by_eq.items()):
        summary[f"{tier}::{equation}"] = {
            "tier": tier, "equation": equation, "cases": len(group),
            "success": sum(r["success_001"] for r in group),
            "success_rate": round(sum(r["success_001"] for r in group) / len(group), 4),
            "median_deficiency_pct": round(statistics.median(r["deficiency_pct"] for r in group), 6),
            "max_deficiency_pct": round(max(r["deficiency_pct"] for r in group), 6),
            "median_ops_ratio_vs_exact": round(statistics.median(r["ops_ratio_vs_exact"] for r in group), 6),
        }

    with open(os.path.join(HERE, "results.json"), "w") as f:
        json.dump({"seed": SEED, "threshold_pct": THRESHOLD, "summary": summary,
                   "rows": rows}, f, indent=1)
    write_csv(os.path.join(HERE, "results.csv"), rows)
    write_csv(os.path.join(ARCHIVE, "success-archive.csv"), success)
    write_csv(os.path.join(ARCHIVE, "failure-archive.csv"), failure)
    with open(os.path.join(ARCHIVE, "success-archive.json"), "w") as f:
        json.dump(success, f, indent=1)
    with open(os.path.join(ARCHIVE, "failure-archive.json"), "w") as f:
        json.dump(failure, f, indent=1)
    make_graph(rows, summary)
    print(f"cases={len(rows)} success={len(success)} failure={len(failure)}")
    for key, s in summary.items():
        print(f"{key:70s} {s['success']:3d}/{s['cases']:3d} "
              f"med_def={s['median_deficiency_pct']:.5f}% max={s['max_deficiency_pct']:.4f}% "
              f"ops_ratio={s['median_ops_ratio_vs_exact']:.5f}")

def delivery_time_equations(C):
    out = {}
    for name, build in [("nearest", lambda: nearest(C)),
                        ("savings", lambda: savings_tour(C)),
                        ("cheap-insertion", lambda: insertion(C, "cheap"))]:
        tour, ops = build()
        t, c, o = local_search(C, tour, or_opt=True)
        out[f"{name}+2opt+oropt"] = (c, ops + o)
    return out

def write_csv(path, rows):
    if not rows: return
    keys = list(rows[0].keys())
    with open(path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=keys); w.writeheader(); w.writerows(rows)

def make_graph(rows, summary):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np

    tsp = {k: v for k, v in summary.items() if v["tier"] == "tsp-distance-exact"}
    labels = [v["equation"] for v in tsp.values()]
    rates = [100 * v["success_rate"] for v in tsp.values()]
    med = [max(v["median_deficiency_pct"], 1e-5) for v in tsp.values()]
    mx = [max(v["max_deficiency_pct"], 1e-5) for v in tsp.values()]

    fig, axes = plt.subplots(2, 2, figsize=(15, 10))
    fig.suptitle("TSP / delivery — deficiency 0.01% success archive comparison", fontsize=15)

    ax = axes[0][0]
    y = np.arange(len(labels))
    ax.barh(y, rates, color="#2e7d32")
    ax.set_yticks(y); ax.set_yticklabels(labels, fontsize=8)
    ax.set_xlabel("exact-verified success rate %  (deficiency <= 0.01%)")
    ax.set_title("Success rate by equation (TSP distance, n=10/12)")
    ax.invert_yaxis(); ax.grid(axis="x", alpha=.3)

    ax = axes[0][1]
    x = np.arange(len(labels)); w = .38
    ax.bar(x - w/2, med, w, label="median deficiency %", color="#1565c0")
    ax.bar(x + w/2, mx, w, label="max deficiency %", color="#c62828")
    ax.axhline(0.01, color="black", linestyle="--", label="0.01% threshold")
    ax.set_yscale("log"); ax.set_xticks(x)
    ax.set_xticklabels(labels, rotation=55, ha="right", fontsize=7)
    ax.set_ylabel("deficiency % (log scale)")
    ax.set_title("Median and worst deficiency by equation")
    ax.legend(fontsize=8); ax.grid(axis="y", alpha=.3)

    ax = axes[1][0]
    for ok, color, label in [(True, "#2e7d32", "success <=0.01%"),
                             (False, "#c62828", "failure >0.01%")]:
        pts = [r for r in rows if r["success_001"] == ok]
        ax.scatter([max(r["ops_ratio_vs_exact"], 1e-6) for r in pts],
                   [max(r["deficiency_pct"], 1e-5) for r in pts],
                   s=14, alpha=.55, color=color, label=label)
    ax.axhline(0.01, color="black", linestyle="--")
    ax.set_xscale("log"); ax.set_yscale("log")
    ax.set_xlabel("operations / exact operations (log scale)")
    ax.set_ylabel("deficiency % (log scale)")
    ax.set_title("Effort against deficiency, all exact tiers")
    ax.legend(fontsize=8); ax.grid(alpha=.3)

    ax = axes[1][1]
    families = ["uniform", "clustered", "corridor", "grid"]
    top = sorted(tsp.values(), key=lambda v: -v["success_rate"])[:6]
    heat = []
    for v in top:
        row = []
        for fam in families:
            group = [r for r in rows if r["tier"] == "tsp-distance-exact"
                     and r["equation"] == v["equation"] and r["family"] == fam]
            row.append(100 * sum(r["success_001"] for r in group) / len(group))
        heat.append(row)
    im = ax.imshow(heat, vmin=0, vmax=100, cmap="RdYlGn")
    ax.set_xticks(range(len(families)))
    ax.set_xticklabels(families, rotation=25, ha="right")
    ax.set_yticks(range(len(top)))
    ax.set_yticklabels([v["equation"] for v in top], fontsize=8)
    for i in range(len(top)):
        for j in range(len(families)):
            ax.text(j, i, f"{heat[i][j]:.0f}%", ha="center", va="center", fontsize=9)
    ax.set_title("Success rate by family, six strongest equations")
    fig.colorbar(im, ax=ax, shrink=.85, label="success %")

    fig.tight_layout(rect=[0, 0, 1, .96])
    fig.savefig(os.path.join(HERE, "comparison-graph.png"), dpi=180)
    fig.savefig(os.path.join(HERE, "comparison-graph.pdf"))
    plt.close(fig)

if __name__ == "__main__":
    main()
