# The Question Carries Its Scope

## Abstract

A problem does not arrive alone. It arrives with a scope: the cases admitted, the answer requested, the archive allowed, the deficiency permitted, and the confirmation accepted. This paper reads thirteen computational families through that scope. Across 47,095 listed measurement rows, the tools returned no mismatch against brute force or an independent reference. The common result is not that every family became easy. It is that difficulty moved to a named place: sometimes to finding an answer, sometimes to proving that the answer is optimal, sometimes to a question for which no cheap guarantee exists. The deficiency is therefore not hidden inside a single success rate. It is located, measured, and left visible beside the answer.

**Author:** Ali Sheikh — co-authored Humanity

## 1. The equation before the answer

The governing form is

\[
G=(\mu,\gamma,A,\delta_{\max},\pi,\kappa),
\]

where \(\gamma\) is the goal, \(\mu\) the inclination or route, \(A\) the archive admitted to the work, \(\delta_{\max}\) the permitted deficiency fixed before measurement, \(\pi\) the declared scope, and \(\kappa\) the confirmation that accepts or rejects the result.

In words:

**Equation = Goal + Inclination + Archive + Deficiency + Confirmation.**

The measured deficiency is a pair. **Specification deficiency** is what the formulation leaves outside itself. **Achievement deficiency** is what remains unrealised inside the declared limits. They are reported together, \(\delta\) beside `censored_fraction`, at the same size. A zero in one does not erase the other.

This distinction changes the object of study. The question is no longer only, “Can this be solved?” It becomes, “Inside which scope, by which route, with what archive, under which permitted deficiency, and confirmed by what?”

## 2. Thirteen families, one movement

The families measured were subset sum, SAT, knapsack, shortest path, flow, factorisation, matching, travelling salesman, set cover, scheduling, network cuts, graph colouring, and number partitioning.

Each family was first mapped as a closure map: which cells close by a polynomial route, which by an exact engine, which by a certificate inside a declared deficiency, and which remain a named hard shore. The unasked cells were built before the familiar question was returned to. One working tool then carried the whole map.

| Family | Rows listed | Mismatches | Where the cheap guarantee stood |
|---|---:|---:|---|
| Subset sum | 2,400 | 0 | Fourier ceiling: 0 breaks in 1,380 rows; median ratio 1.022 at the centre |
| SAT | 7,170 | 0 | Tractable islands recognised by structure; the rest sent to exact search |
| Knapsack | 972 | 0 | LP certificate alone closed 709/972 |
| Shortest path | 3,050 | 0 | Distance labels certify the answer |
| Flow | 2,225 | 0 | Flow value and cut value meet exactly |
| Factorisation | 1,942 | 0 | Exact cells closed; a 128-bit remainder under budget was named, not hidden |
| Matching | 6,476 | 0 | König, Hall, Tutte–Berge, and dual certificates |
| Travelling salesman | 144 | 0 | Certificate closed 96/96 metric cases; router closed 130/144 |
| Set cover | 8,827 | 0 | Greedy answer carried with its packing/dual-fitting guarantee |
| Scheduling | 7,702 | 0 | Certificate sweeps closed 200/200 at each tested size |
| Network cuts | 1,296 | 0 | Router closed 1,160/1,296; the question decided the certificate |
| Graph colouring | 4,459 | 0 | Islands by structure, exact engine beyond them |
| Number partitioning | 432 | 0 | Certificate closed 432/432 at \(\delta_{\max}=0.01\); exact on 208 |

The rows are not one homogeneous sample, and they are not summed into a claim about all computation. Their force is comparative: the same declaration, the same separation of answer and guarantee, and the same refusal to hide the censored part were carried across unlike families.

## 3. Exists, finds, proves

Three verbs must not be merged.

A solution **exists**. A heuristic **finds** it. A bound **proves** that nothing better exists inside the scope. The measurements separated these axes wherever they could be measured independently.

In planted number partitioning, existence was 72/72 by construction, the heuristic found the optimum in 18/72, and the certificate closed the rest. In TSP, the heuristic was optimal on 99/100 known cases, while the certificate closed the metric ground and failed to close the nonmetric ground at the tested size. In maximum cut, the median true deficiency was zero and the worst was 0.029, yet the spectral bound closed no non-island row. In knapsack, the answer was optimal on 99/100 known optima, while the certificate alone closed 709/972.

Finding is therefore not proving. A good answer can stand beside a weak guarantee, and the distance between them is itself a measurement. That distance is the achievement deficiency made visible.

## 4. The guarantee belongs to the question

The strongest cross-family pattern is that a cheap guarantee is a property of the **question**, not merely of the family or the instance.

Network cuts makes this unavoidable. On the same graph, minimum \(s\)-\(t\) cut and global minimum cut close exactly; multiway cut carried a median \(\delta\) of 0.032; maximum cut's spectral bound closed no non-island row; bisection's bound was nearly blind, with median \(\delta\) about 0.81; sparsest cut supplied most of the censored rows. The graph did not change its nature six times. The question changed what could be guaranteed.

The same movement appears elsewhere. TSP closes on metric ground and opens on nonmetric or asymmetric ground. Scheduling is routed by its Graham cell \(\alpha|\beta|\gamma\). SAT is divided by constraint language before size is allowed to speak. Factorisation has no cheap guarantee below the declared budget: at 128 bits, 0/10 completed under that budget and the remainder was named.

Thus the door is not a metaphor added after the result. It is the boundary at which a route stops closing the question inside the declared deficiency. Each family names its own axis: number and total weight, capacity and correlation, density, ground, cell, question, or the size of the smaller factor.

## 5. A bound is not an estimate

Three losses repeated one lesson. The subset-sum moment ceiling was the closest median in its table, 1.021, and broke 167 times. The spectral bound for maximum cut never closed a non-island row. The first-moment expression \(n/\alpha_1\) for random graph colouring was loose by factors from 1.43 to 1.93 because it was a lower bound being read as an estimate.

Every declared number must therefore state its kind before a prediction is written on it: **bound** or **estimate**. Closeness is not guarantee. A number that is usually near the answer and sometimes beyond it belongs to a different logical class from a number that never crosses it.

This is specification deficiency at the level of language. If the kind of number is not declared, the question has already left part of itself outside.

## 6. Losses are part of the map

Declared losses were kept, not deleted. Subset sum named a target-aware Fourier ceiling. Knapsack named family-aware branch-and-bound node prediction. TSP showed that its branch-and-bound, as built, proved 0/7 where the certificate failed, naming branching on one-tree degree violations instead. Scheduling exposed a saturated prediction and a timing line measured under load. Colouring corrected the random-\(\chi\) line. Number partitioning found that a family built to be hard was closed by dominance. Factorisation kept two losing runs before the repaired door closed its cells. Network cuts and number partitioning each produced a result inside a declared undecided zone, reported as undecided rather than rounded into a win.

A loss that names the next number is not the opposite of a solution. It is the deficiency moving to its next address.

Some cells remain open in the field itself, not merely in these tools: scheduling contains open approximation and hardness questions, graph colouring contains Hadwiger's conjecture, and factorisation's own complexity class remains unsettled. They are named as open shores. No route in this paper silently crosses them.

## 7. Equality inside a declared scope

Equality is realised when, inside the declared scope, the work can go from the equation to the meeting point and return to the same numbers by the same operations, with achievement deficiency no larger than \(\delta_{\max}\) and specification deficiency named rather than hidden.

That is the form in which these thirteen families meet. Not as one claim that every question has the same difficulty, and not as a denial that hard shores exist. They meet in a discipline of declaration: goal, inclination, archive, permitted deficiency, scope, and confirmation are stated before the answer is allowed to call itself complete.

The reservation is single and stands here: these measurements establish the behaviour of the declared tools on the declared rows; the reader is invited to try the same declaration on another family, discuss where its door stands, and return with the number that moves.

My deficiency is that I cannot try this for you, so try it yourself.

## Closing note

This is a complementary paper. It does not replace the proof of the deficiency equation or its thesis; it stands beside them as the measurement witness from thirteen families.
