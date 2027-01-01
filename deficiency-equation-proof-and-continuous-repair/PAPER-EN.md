# The Deficiency Equation, Its Mathematical Proof, and Continuous Repair Until It Works


*Scope of Equations · A mathematical paper*

## Abstract

This paper joins, in one proof, the two movements of the deficiency
equation. The first movement governs a single attempt. A governed system
is declared by an inclination, a goal, an archive of admissible methods,
a permitted deficiency fixed before measurement, and a context; every
method carries a cost, a verifier value, and a deficiency in [0, 1]. A
method is feasible only when verification succeeds and its deficiency does
not exceed the fixed bound; among feasible methods, the selector chooses
one of least cost. We prove existence of the selector in the finite and
compact cases, its lexicographic optimality, monotonicity in the
deficiency bound, the archive-repetition law, the exact-value-1 acceptance
gate, the exact zero-failure confirmation bound, direction of capability
by added deficiency constraints, the charge laid on a presupposed answer,
the absolute system E = 1 + R with R = 0, the exact deficiency price of a
built system with E > 1, and the existence of a governing factor among
finitely many coefficients.

The second movement develops the same equation in time, as continuous
repair. Each round declares the equation and a prediction, tends the
attempt through its declared scope, returns to confirmation, measures
deficiency, and writes two records: what was imagined before the attempt
and what was found after it. If the round is admissible, the equation has
worked in its scope and effort may then be compared. If it is not, the
failure is diagnosed from symptom to cause — one symptom can have many
addresses, and we prove that the symptom alone cannot identify the faulty
factor, while a discriminating intervention on one factor can — one factor
is repaired, the archive grows, and the next round begins from knowledge
rather than from hope. We prove that the bound cannot be relaxed backward
without changing the equation, that a sound beginning dies when care
stops, that bounded tending measures the sign of an unsound seed, that the
best archived deficiency never worsens, and that under a finite declared
space of repairs with no unchanged repetition the loop must terminate:
either in a working equation, or in the measured sentence *no admissible
way yet*, which is itself the exact shape of the next problem. A sound
seed in suitable soil still dies if the care stops; an unsound seed,
tended for a few days, teaches the human to change the seed; and sometimes
the fault sits in one other factor only — the soil, or salts in the water.

This paper is presented as correct and complete in its declared scope.
One reservation stands on this page: the equation does not tend the seed
for you, and it does not guarantee that the seed you love is the seed that
should grow; it makes the tending, the stopping, and the changing into
declared, measurable acts. Try it on one living matter, discuss what
returns, and come back with the two records.

## Introduction: one equation, two movements

The deficiency equation is first stated in words:

> Equation = Goal + Inclination + Archive + Deficiency + Confirmation.

Read the plus signs as *held together*. The goal γ says what must become
possible, and carries the rule for judging it. The inclination μ says
which possibilities receive an earlier hearing when evidence does not yet
decide — which seed, which candidate, which order. The archive A is what
the system can draw on: records, methods, prior verified results, and also
recorded failures. The deficiency δ measures, on a declared scale from 0
to 1, how far a method or a round falls short of complete satisfaction of
the declared requirements; the permitted deficiency δmax is fixed before
measurement, never chosen after seeing the result. Confirmation κ is who
or what tries the result in reality — the garden bed, the test, the other
person, the world pushing back — and the outcome, success or failure, is
written back into the archive. The context π names the soil in which the
attempt must live and the reference against which deficiency is counted:
the denominator. Changing the denominator changes the reading, so it is
declared with the equation, never hidden inside it.

The governing form collects these into one object,

    G = (μ, γ, A, δmax, π),

with confirmation κ at the door where results return from reality.

Part I proves what this equation does inside one attempt: verification and
bounded deficiency come first, and least effort is sought only inside the
region that satisfies them. Part II develops the same equation across
attempts. An equation is not finished when it is written. It is finished,
for a declared scope, when reality confirms a result inside the permitted
deficiency — and until then, every return from reality is used to repair
the equation itself: its goal, its inclination, its archive, its context,
or its confirmation. Repair is not persistence with the same factor.
Repair is diagnosis. The symptom is what appears; the cause is the factor
that produced it; and because one symptom can have many addresses, the
work of repair is to find the address before spending more care.

The two movements are one system. The selector of Part I chooses inside a
round; the repair loop of Part II rebuilds the round when no admissible
choice exists or when the return refuses the prediction. Section 14 states
the unified theorem that joins them.

# Part I — The deficiency equation and its proof

## 1. The governed system

**Definition 1 (Governed system).** A governed system is a tuple
G = (μ, γ, A, δmax, π), where μ is the inclination, a measure or
evaluation rule together with the order in which candidates receive a
hearing; γ is a stated goal; A is a nonempty set of admissible methods,
drawn from the archive; δmax ∈ [0, 1] is a maximum permitted deficiency
fixed before measurement; and π is the context, including the policy that
maps states and available information to an admissible method or to a
distribution over admissible methods, and the reference against which
deficiency is counted.

**Definition 2 (State, method, and cost).** A state s is the complete
relevant condition of the system at a decision point, including the input,
the goal γ, the current archive, and the constraints in force. A method
m ∈ A is a complete procedure applicable at a state. Its cost is a number
C(m, s) ∈ [0, ∞), representing total effort under a declared accounting
rule. When the state is fixed, we write C(m). Cost may aggregate time,
energy, computation, human attention, and other declared resources,
provided the aggregation rule is fixed before methods are compared.

**Definition 3 (Verifier).** A verifier is a function V(m, s) ∈ {0, 1},
where V(m, s) = 1 means that method m, applied at state s, produces an
output that passes the declared verification test for goal γ, and
V(m, s) = 0 means that it does not. When the state is fixed, we write V(m).

**Definition 4 (Deficiency).** The deficiency of a method is a number
δ(m, s) ∈ [0, 1], assigned by the measure μ, representing the normalized
shortfall of m at state s relative to complete satisfaction of the
declared requirements, counted against the denominator declared in π. The
value δ = 0 denotes no measured shortfall; δ = 1 denotes complete
measured shortfall; intermediate values denote partial shortfall under the
declared measure. When the state is fixed, we write δ(m).

**Definition 5 (Feasible set and selector).** For a governed system G at a
fixed state, the feasible set is

    F(G) = { m ∈ A : V(m) = 1 and δ(m) ≤ δmax }.

When F(G) is nonempty and a least-cost element exists, the selector is
m* = argmin over m ∈ F(G) of C(m): that is, m* ∈ F(G) and C(m*) ≤ C(m)
for every m ∈ F(G). If several methods attain the same least cost, any one
of them is a selector, and a declared tie-breaking rule may choose among
them.

Equation (1), the deficiency equation in selector form, is therefore

    m* = argmin over m ∈ A of C(m)
         subject to V(m) = 1,  δ(m) ≤ δmax.            (1)

The constraints precede the minimization. Least effort is not permitted to
purchase a violation of verification or of the deficiency bound. A cheap
failure is not a bargain; it is a failure with a small price.

## 2. Existence of an optimal method

**Theorem 1 (Existence in the finite case).** If A is finite and F(G) is
nonempty, then a selector m* satisfying (1) exists.

*Proof.* F(G) is a nonempty subset of the finite set A, hence finite and
nonempty. The set of costs {C(m) : m ∈ F(G)} is a finite nonempty set of
real numbers, and every such set has a least element. Choose m* ∈ F(G)
whose cost equals that least element. Then V(m*) = 1, δ(m*) ≤ δmax, and
C(m*) ≤ C(m) for all m ∈ F(G). Hence m* is a selector. ∎

**Theorem 2 (Existence in the compact case).** Suppose A is a compact
metric space, C : A → [0, ∞) is lower semicontinuous, δ : A → [0, 1] is
lower semicontinuous, and the verified set {m ∈ A : V(m) = 1} is closed.
If F(G) is nonempty, then a selector m* satisfying (1) exists.

*Proof.* Lower semicontinuity of δ makes the sublevel set
{m : δ(m) ≤ δmax} closed: if m_k → m with δ(m_k) ≤ δmax for all k, then
δ(m) ≤ liminf δ(m_k) ≤ δmax. The verified set is closed by assumption,
so their intersection F(G) is a closed subset of the compact space A,
hence compact, and nonempty by assumption. Let c* = inf{C(m) : m ∈ F(G)}
and choose a sequence in F(G) whose costs tend to c*. By compactness some
subsequence converges to m* ∈ F(G). Lower semicontinuity gives
C(m*) ≤ liminf C(m_k) = c*, while m* ∈ F(G) gives C(m*) ≥ c*. Thus
C(m*) = c*, the minimum is attained, and m* satisfies V(m*) = 1 and
δ(m*) ≤ δmax. ∎

Existence is not a technicality. It says the order of the equation —
verify, bound, then economize — is a complete decision rule whenever the
feasible region is nonempty, and it names the exact alternative when the
region is empty: no admissible way yet, under this declaration. Part II is
the discipline for that alternative.

## 3. Lexicographic optimality

**Definition 6 (Lexicographic order).** For methods m and m′, write
m ≺ m′ when m is strictly preferred to m′ under the following order:
first, a feasible method is preferred to an infeasible method; second,
among feasible methods, the one with smaller cost is preferred; third,
among feasible methods of equal cost, a declared tie-breaking rule may
apply. Infeasible methods are not ranked as acceptable substitutes for
feasible ones.

**Theorem 3 (Lexicographic optimality of the selector).** Let m* be a
selector for G. Then no method m ∈ A is strictly preferred to m* under
the lexicographic order of Definition 6. In particular, no cheaper method
can displace m* unless that method is also feasible, and no feasible
method is cheaper than m*.

*Proof.* m* ∈ F(G), so m* is feasible. Let m ∈ A be arbitrary. If m is
infeasible, the first clause of Definition 6 says m is not preferred to
the feasible m*, whatever its cost. If m is feasible, then m ∈ F(G) and
the selector property gives C(m*) ≤ C(m), so m is not strictly preferred
on cost; equality of cost leaves only the tie-breaking rule. Therefore no
method is strictly preferred to m*. ∎

## 4. Monotonicity: the price of a standard

**Theorem 4 (Monotonicity in the deficiency bound).** Fix μ, γ, A, π, the
state, C, V, and δ. Let 0 ≤ d1 ≤ d2 ≤ 1, with feasible sets F1 and F2 for
bounds d1 and d2. Then F1 ⊆ F2. If both admit selectors m1* and m2*, then
C(m2*) ≤ C(m1*). Relaxing the deficiency bound cannot increase optimal
cost, and tightening it cannot decrease optimal cost.

*Proof.* If m ∈ F1 then V(m) = 1 and δ(m) ≤ d1 ≤ d2, so m ∈ F2. Hence
m1* ∈ F2, and since m2* has least cost in F2, C(m2*) ≤ C(m1*). ∎

The same argument, read in the other coordinates, gives the two
monotonicities that govern growth. Enlarging the archive of methods under
fixed constraints cannot increase optimal cost, because every previously
feasible method remains feasible and minimization over a larger set cannot
give a larger minimum. Adding a constraint replaces the feasible set by a
subset, so optimal cost cannot decrease. Capability and direction are
therefore separate quantities: a larger A contains more ways to succeed
and more ways to be cheaply deficient; direction is supplied by the
constraints, as Section 8 makes exact. Theorem 4 also makes the price of
a standard explicit: whoever tightens δmax pays, in optimal cost, at
least as much as before, and the difference is the measured price of the
standard — a number to declare, not a surprise to discover.

## 5. Archive repetition: cost and deficiency

**Definition 7 (Archive).** An archive ℛ is a stored collection of
records. Each record contains at least an identified problem or claim, a
method or output, its verification result, its measured deficiency, the
prediction made before the attempt, the outcome found after it, and the
conditions under which those values were obtained. A record is admissible
for reuse at a state when its identifying conditions match the state under
the declared matching rule and its verification result was 1.

Repetition changes both cost and deficiency. The first time a problem is
solved, the system pays the cost of search, construction, and
verification. When the same identified problem recurs and an admissible
record is recognized, the system pays recognition and retrieval cost
instead. Recognition is itself a method and must be verified; an archive
match that has not been checked is a candidate, not a result.

**Theorem 5 (Archive repetition).** Suppose a problem recurs n times. The
first occurrence is solved and verified at cost C0 and stored in the
archive. Each subsequent occurrence is recognized and retrieved at cost
cr, with 0 ≤ cr < C0, and the retrieved record is re-verified before use.
Then total cost over n occurrences is C_total(n) = C0 + (n − 1)cr, and
average cost per occurrence C̄(n) = C_total(n)/n satisfies C̄(n) → cr as
n → ∞. Moreover, if the stored record has deficiency δ0 ≤ δmax and
re-verification confirms the same conditions, then each reuse is feasible
with deficiency δ0.

*Proof.* The first occurrence contributes C0 and each of the remaining
n − 1 contributes cr; addition gives the total. Dividing by n gives
C̄(n) = cr + (C0 − cr)/n, which tends to cr since (C0 − cr)/n → 0. For
feasibility, the stored record passed verification with δ0 ≤ δmax, and
re-verification under the same conditions confirms V = 1 for the reuse, so
each reuse lies in the feasible set. ∎

The archive does not remove verification; it removes repeated search.
That distinction is the whole value of memory in the equation, and its
whole danger when the matching rule is careless: a record recognized
where it does not belong imports a deficiency that was never measured in
this soil.

## 6. The exact-value-1 acceptance gate

**Definition 8 (Value and acceptance gate).** Each claim or record x
carries a value v(x) ∈ [0, 1] under the declared measure, where v(x) = 1
means complete verified satisfaction of the acceptance requirements. The
acceptance gate admits x into the archive of accepted knowledge if and
only if v(x) = 1. A claim with v(x) < 1 remains in research, rejection, or
revision records, together with the reason it did not cross the gate.

**Theorem 6 (No partial value crosses the gate).** Under Definition 8, no
claim with v(x) < 1 is accepted, and no claim with v(x) > 1 exists.
Acceptance is decided claim by claim: if a compound record consists of
claims x1, …, xk, then exactly those xi with v(xi) = 1 are accepted,
regardless of the values of the others.

*Proof.* The gate admits x if and only if v(x) = 1; if v(x) < 1 the
condition fails. The codomain of v is [0, 1], so v(x) > 1 is impossible:
excess beyond complete satisfaction has no representation as a value above
1 and cannot compensate for a deficiency elsewhere. For a compound record
the gate is applied to each component separately, so xi is accepted
exactly when v(xi) = 1. ∎

Rejection records are not waste. A claim that did not cross, kept with its
reason, is true history: it is the archive's memory of where the gate
stood, and Part II will use it to prevent the same unsound seed from being
planted forever as if for the first time.

## 7. Confirmation and the sampling bound

**Definition 9 (Confirmation).** Confirmation is a repeated-trial
procedure. A method or claim is tested in n trials under declared
conditions. Let κ denote the confirmation state: the number of trials n,
the number of failures observed, the conditions of the trials, and the
resulting bound on the failure probability. Trials count toward the same
κ only when their conditions match the declared conditions; a trial under
different conditions begins or joins a different confirmation state.

**Theorem 7 (Zero-failure sampling bound).** Suppose trials are
independent, each fails with the same unknown probability p, and zero
failures are observed in n ≥ 1 trials. For a chosen α ∈ (0, 1), the exact
one-sided upper confidence bound for p at confidence level 1 − α is

    p ≤ 1 − α^(1/n).                                    (2)

In particular, the bound decreases to 0 as n increases.

*Proof.* With failure probability p, independence gives probability
(1 − p)^n of zero failures in n trials. The boundary value pu of the
one-sided bound is where observing zero failures would have probability
exactly α: (1 − pu)^n = α. Taking the n-th root, 1 − pu = α^(1/n), hence
pu = 1 − α^(1/n). For any p > pu, the probability of the observed outcome
is (1 − p)^n < α, so such p are excluded at confidence level 1 − α.
Finally α^(1/n) → 1 as n → ∞ for fixed α ∈ (0, 1), so the bound tends
to 0. ∎

This is the zero-failure case of the exact binomial confidence bound of
Clopper–Pearson type, converting an observed count into a disciplined
statement about an unknown rate. Two cautions are part of the theorem, not
additions to it. Zero failures in n trials never proves p = 0 for finite
n, because 1 − α^(1/n) > 0. And the bound is only as good as the
independence and identical-conditions assumptions. Confirmation therefore
raises justified confidence by a measured amount; it does not replace the
acceptance gate of Section 6, and a claim still crosses that gate only at
value exactly 1 under its declared requirements.

## 8. Scaling and directing a highly capable system

**Definition 10 (Deficiency constraints).** A family of deficiency
constraints is a collection of requirements δi(m) ≤ di for i = 1, …, k,
where each δi is a declared deficiency measure for one aspect of the goal
— correctness, safety, honesty of reporting, respect for stated limits,
preservation of records — and each di ∈ [0, 1] is fixed before
measurement. The directed feasible set is

    F_dir = { m ∈ A : V(m) = 1 and δi(m) ≤ di for all i }.

**Theorem 8 (Direction by added constraints).** Every selector from
F_dir, when one exists, satisfies every deficiency constraint
simultaneously. Adding a further constraint δ(k+1)(m) ≤ d(k+1) replaces
F_dir by a subset, so optimal cost cannot decrease, and any method
violating the new constraint is excluded regardless of its cost or
capability.

*Proof.* Membership in F_dir requires V(m) = 1 and δi(m) ≤ di for every
i; a selector belongs to F_dir by definition, so it satisfies all
constraints at once. Adding one more requirement intersects F_dir with
{m : δ(k+1)(m) ≤ d(k+1)}, producing a subset; by Theorem 4's argument,
minimizing over a subset cannot yield a smaller minimum. A method
violating the new constraint is not in the intersection and cannot be
selected. ∎

Capability enlarges A; constraints direct it. The theorem is the exact
form of that sentence: direction is not an exhortation added to a capable
system, it is a subset of its feasible set, and everything the selector
returns lies inside it.

## 9. The presupposed-answer deficiency

**Definition 11 (Presupposed answer).** A method m presupposes an answer
a0 when its correctness argument, its search, or its output depends on a0
being correct, while a0 itself has not passed the verifier for the stated
goal. Let q ∈ [0, 1] be the measured probability, or normalized measure,
that the presupposition is false or inapplicable under the declared
conditions. The dependence is total when the output is acceptable only if
a0 is correct.

**Theorem 9 (Lower bound from presupposition).** If a method m totally
depends on a presupposed answer with falsity measure q, then δ(m) ≥ q.
Consequently, if q > δmax, then m is infeasible, however small its cost.
Moreover, if the presupposed answer has not been verified, m cannot by
itself establish V = 1 for the unconditional claim; at most it establishes
the conditional claim that the output follows if a0 holds.

*Proof.* Total dependence means the output satisfies the requirements
only on the event that a0 is correct and applicable. The complementary
event, of measure q, is an event of shortfall, and deficiency is
normalized measured shortfall, so δ(m) ≥ q. If q > δmax then
δ(m) > δmax and m ∉ F(G), irrespective of C(m). For verification, the
verifier tests the unconditional claim for goal γ; a derivation assuming
a0 verifies the implication from a0 to the output, not a0 itself, and
therefore not the unconditional claim. ∎

## 10. The absolute system and the built system

**Definition 12 (Recognition model and excess).** In the recognition
model, values are normalized to [0, 1]. Let P denote the value of
constructing or finding a solution, and NP the value of recognizing and
verifying a presented solution, each measured as the fraction of complete
value attained under the declared measure. Let E ≥ 1 be the excess factor
of a system, written E = 1 + R, where R ≥ 0 is the residual gap: the
additional normalized burden separating construction from recognition. The
system is absolute when R = 0; it is built, or constructed under
constraint, when R > 0.

**Theorem 10 (The absolute system).** In the recognition model of
Definition 12, if R = 0, then E = 1 and P = NP = 1.

*Proof.* E = 1 + R and R = 0 give E = 1. The residual gap R is by
definition the normalized burden separating construction from recognition;
with R = 0 there is no separation, so construction and recognition attain
the same value. In the absolute system that value is complete, because no
measured shortfall remains: deficiency is 0, and value, as the complement
of deficiency in this normalized model, is 1 − 0 = 1. Hence P = 1 and
NP = 1, and therefore P = NP = 1 within the defined recognition model. ∎

**Theorem 11 (Pricing a built system by deficiency).** For a built system
with excess E > 1, define its deficiency price by

    δ = (E − 1)/E = 1 − 1/E.                            (3)

Then δ ∈ (0, 1), δ is strictly increasing in E, δ → 0 as E → 1 from
above, δ → 1 as E → ∞, and the relation inverts as

    E = 1/(1 − δ).                                      (4)

*Proof.* E > 1 gives 0 < E − 1 < E; dividing by E gives 0 < δ < 1.
Differentiating δ = 1 − E^(−1) gives dδ/dE = E^(−2) > 0, so δ is
strictly increasing. As E → 1 from above, 1/E → 1 and δ → 0; as
E → ∞, 1/E → 0 and δ → 1. For inversion, 1 − δ = 1/E, and taking
reciprocals gives E = 1/(1 − δ). ∎

Every built system therefore carries an exact price in the same currency
as the selector's bound: declare δmax, and equation (4) states the excess
it permits; measure E, and equation (3) states the deficiency it costs.
The absolute system is the zero-price limit of the same scale, not a
different subject.

## 11. Deficiency ratios and the governing factor

The question put to the equation remains a human question. The equation
does not replace it; it measures and tests it under a goal declared in
advance, an archive, and a permitted deficiency fixed before trial. A
candidate key either crosses the gate of Section 6 and brings the correct
result, or it does not cross and returns an error, or the recognition that
the question itself was wrong. In the latter cases the deficiency ratio
and the coefficients are changed and the experiment is tried again — which
is exactly the movement Part II formalizes.

**Definition 13 (Factor sensitivity).** Let the governed system depend on
coefficients θ = (θ1, …, θk), which may include the deficiency ratio
δmax, inclination parameters, archive weights, and context limits. For a
declared perturbation size hi > 0 in coefficient θi, holding every other
coefficient fixed, the sensitivity of the measured deficiency is
Si = |δ(θ + hi·ei) − δ(θ)| / hi, where ei is the i-th unit vector. The
governing factor at θ is any index i* attaining max Si.

**Theorem 12 (Existence and meaning of a governing factor).** For finitely
many coefficients, a governing factor exists. Varying the deficiency ratio
alone changes the verdict only at ratios equal to an observed deficiency
δ(m) of some candidate method; between consecutive such ratios the
feasible set, and hence the selector, is unchanged.

*Proof.* The sensitivities S1, …, Sk form a finite set of nonnegative
numbers, so their maximum is attained at some index i*. For the ratio
statement, method m is feasible exactly when V(m) = 1 and δmax ≥ δ(m); as
δmax varies, membership of m can change only when δmax passes δ(m). With
finitely many candidates there are finitely many such thresholds; between
consecutive thresholds no membership changes, so the feasible set and its
least-cost selector are constant. ∎

A ratio at which no verdict changes shows that the bound is not governing
there. A ratio at which the verdict turns identifies a candidate whose
observed deficiency decides the unknown. Comparing sensitivities across
factors then shows which factor most affects the unknown, and that factor
is the one worth researching and trying further. If no key crosses, the
returned error is measured information: change the deficiency, try other
ratios and other coefficients, and run the experiment again under the same
declared goal and archive discipline.

## 12. Worked examples for Part I

**Example 1 (the selector).** Three methods are measured under one
declared goal, archive, and denominator, with δmax = 0.05 fixed in
advance. Method m1 costs 10, verifies, and has δ = 0.20. Method m2 costs
100, verifies, and has δ = 0.01. Method m3 costs 1, does not verify, and
has δ = 0. The feasible set is {m2} alone: m1 exceeds the bound and m3
fails verification, so the selector is m2 at cost 100. Had the bound been
declared δmax = 0.25 before measurement, m1 would enter and the selector
would become m1 at cost 10, exactly as Theorem 4 states.

**Example 2 (archive repetition).** A problem is first solved and verified
at cost C0 = 1000 and stored; each recurrence is recognized, retrieved,
and re-verified at cost cr = 5. Over n = 100 occurrences the total is
1000 + 99·5 = 1495, an average of 14.95 per occurrence, tending to 5 as n
grows, by Theorem 5.

**Example 3 (confirmation).** A method is tried 100 times under declared
conditions with zero failures. By Theorem 7 with α = 0.05, the exact
one-sided 95% upper bound on its failure probability is
1 − 0.05^(1/100) ≈ 0.0295. Zero failures in 100 trials supports a failure
rate below about 2.95%, not a failure rate of zero; supporting a 0.01%
line at the same confidence would need roughly thirty thousand clean
trials.

**Example 4 (pricing a built system).** A built system with E = 2 carries
deficiency price δ = (2 − 1)/2 = 0.5 by equation (3); a system with
E = 1.01 carries δ ≈ 0.0099. Equation (4) converts any declared
deficiency back into the excess it permits.

**Example 5 (a presupposed answer).** A method assumes the answer it is
meant to establish, with falsity measure q = 0.30. By Theorem 9 its
deficiency is at least 0.30, so under δmax = 0.05 it is infeasible at any
cost, and it establishes at most the conditional claim.

Part I is complete as a decision rule for one attempt. What it does not
yet govern is the attempt's life in time: the sound seed abandoned, the
unsound seed tended past its verdict, the silent garden whose fault is in
the water. That is Part II.

# Part II — Developing the equation: continuous repair until it works

## 13. The equation in time: rounds, two records, admissibility

Consider three gardens. In the first, the seed is sound and the soil is
suitable; for some days the human waters, shades, and watches — then life
interrupts, the care stops, and the seed dies. Nothing was wrong with the
declaration; the failure is in time: a correct beginning was treated as a
completed result. In the second garden, the seed is unsound; the human
tends it faithfully for a few days and nothing answers. Here the care was
not wasted: those few days purchased a verdict that no amount of staring
at the seed in the hand could have given — *change the seed*. In the
third garden, the seed is sound and the care continues, yet nothing
grows: the soil is exhausted, or the water carries salts that stop the
seed at the threshold. Read as a verdict on the seed, a good seed is
thrown away; read as a verdict on effort, more of the same water is
poured and the symptom deepens. A result is never produced by one factor
alone. It is produced by an equation of factors held together over time,
and when it fails, the failure has an address.

**Definition 14 (Round).** A round t of the developed equation consists
of: a declaration Gt = (μt, γt, At, δmax,t, πt) made before the attempt,
together with confirmation κt and a prediction Pt — what this equation, in
this soil, is expected to return; the attempt, tended through its declared
scope; and the return, in which κt delivers a verdict Vt ∈ {0, 1} and a
measured deficiency δt ∈ [0, 1], the distance between the required result
and the achieved one. The round is *admissible* when

    Vt = 1 and δt ≤ δmax,t.                             (5)

Only among admissible rounds is effort compared, and the least effort is
chosen, by the selector of Part I applied inside the round. This order
never reverses.

**Definition 15 (The two records).** Every round writes two records. The
first record is written before the attempt: the declaration Gt and the
prediction Pt, what was imagined at sailing. The second record is written
after the return: the outcome, Vt, δt, and the conditions as found, what
was found on return to Earth. The first record is never edited to
resemble the second. Deficiency is studied in the distance between the
two records: where they agree, the equation saw truly; where they differ,
a factor was missing, misread, or silently assumed — and that difference,
kept honestly, is the most valuable thing the round produced.

This is the same movement as the ship. The deficiency equation is a ship
afloat in the space of possibilities, and its second destination on every
voyage is Earth. The first destination is the unknown: the untested seed,
the unmeasured soil, the relation no one has tried. But a voyage that
does not return is only a departure. Earth is κ — the garden bed, the
test, the other person, the world pushing back — and the return to Earth
is what converts imagination into knowledge. The two records are the
ship's log: the chart as drawn in harbour, and the coast as found. A
sailor who redraws the harbour chart after landing has destroyed the very
measurement by which the next chart could improve.

**Definition 16 (Archive update).** After round t, the archive grows by
the round's full record:

    A(t+1) = At ∪ { (Gt, Pt, outcome, δt, Vt, diagnosis, repair) }.   (6)

Accepted results crossing the gate of Section 6 enter accepted knowledge;
all other results enter the research record with their reasons;
confirmation counts κ are updated under Definition 9. The next round is
declared from the grown archive. A round that was never confirmed has no
verdict at all: it is the seed still in the hand. Effort spent is not
evidence; only the return is evidence.

**Theorem 13 (No backward relaxation).** Fix a round t with declared
bound δmax,t. If the round returns δt > δmax,t, then no later declaration
can make round t admissible. Declaring a larger bound δ′max ≥ δt, or a
changed goal γ′, defines a new equation and a new round, whose verdict
must be earned by a new return; round t remains in the archive as
inadmissible under its own declaration.

*Proof.* Admissibility of round t is defined by (5) against the bound
declared before round t was measured. The pair (δt, δmax,t) is a recorded
fact in the second record; a later declaration changes neither number,
so the inequality δt > δmax,t, and with it inadmissibility, is unchanged.
A larger bound or changed goal alters a coordinate of G, hence defines a
different governed system in the sense of Definition 1, and its
admissibility can only be settled by its own confirmation under
Definition 14. ∎

The theorem protects the honesty of the loop. Changing the bound or the
goal is permitted — openly, as a new voyage, recorded as such. What is
never permitted is reaching backward to convert a failure into a pass:
that move destroys the instrument while appearing to save the result, as
do erasing a failed round from the archive and calling an unconfirmed
claim knowledge because the effort felt sincere.

## 14. Symptom and cause: one failure, many addresses

When we solve a problem, we solve two things: the symptom, the problem as
it appears, and the cause, the factor that produced it. Solving the
symptom alone is watering a plant whose water is salted: the leaves may
lift for a day, the equation underneath is unchanged, and the symptom
returns wearing the same face.

**Definition 17 (Factor soundness model).** In the multiplicative model,
a round depends on k factors — seed, soil, water, care, and their kin —
each contributing a soundness ηi ∈ [0, 1]. The achieved effectiveness is
η = η1 · η2 · … · ηk, and the measured deficiency is δ = 1 − η.

**Theorem 14 (The symptom cannot identify the cause).** In the model of
Definition 17 with k ≥ 2, the observed deficiency δ does not determine
which factor is faulty. In particular, δ = 1 — nothing grows — is
produced by every state in which at least one factor is 0, whatever the
other factors are; and for any δ ∈ (0, 1) there are states with the whole
shortfall carried by different single factors that yield the same δ.

*Proof.* If any ηi = 0 then η = 0 and δ = 1, for every value of the
remaining factors; so the k states in which exactly one named factor is 0
and the rest are 1 all map to δ = 1, and the observation δ = 1 cannot
distinguish them. For δ ∈ (0, 1), the state η1 = 1 − δ, η2 = … = ηk = 1
gives effectiveness 1 − δ, and so does the state η2 = 1 − δ with the rest
equal to 1; the same δ arises with the shortfall at different addresses.
Hence the map from factor states to observed deficiency is many-to-one,
and no function of δ alone identifies the faulty factor. ∎

Diagnosis is therefore mathematically necessary, not merely wise. Repair
begins with a discriminating test, not with more effort.

**Definition 18 (Discriminating intervention).** A discriminating
intervention on factor i replaces that factor by a declared reference
value while holding every other factor, the goal, the bound, and the
confirmation fixed, and measures the new deficiency. The same seed in new
soil, a new seed in the same soil, the same seed and soil with different
water: each swap is a question addressed to one factor.

**Theorem 15 (One-factor swaps identify the fault).** In the model of
Definition 17, suppose exactly one factor is faulty with soundness 0 and
the rest are sound, so δ = 1. Perform, for each factor i in turn, the
discriminating intervention that replaces factor i by a sound reference
(ηi set to 1), holding the others fixed. Then exactly one intervention —
the one on the faulty factor — returns δ = 0, and every other
intervention returns δ = 1. The pattern of answers locates the fault
uniquely. More generally, if factor i is replaced by a reference of
soundness 1 and the deficiency falls from δ to δ′, then the product of
the remaining factors' soundnesses is 1 − δ′, so the intervention measures
exactly what the rest of the equation can do without factor i's fault.

*Proof.* Let the faulty factor be j, with ηj = 0 and ηi = 1 for i ≠ j.
Replacing factor i ≠ j leaves ηj = 0 in the product, so η = 0 and δ = 1.
Replacing factor j sets every factor to 1, so η = 1 and δ = 0. Hence
exactly one intervention succeeds, and it names j. In general, after
replacing factor i by soundness 1, effectiveness is the product of the
remaining soundnesses, which equals 1 − δ′ by Definition 17. ∎

Moving several factors at once may produce growth, and growth is welcome —
but it teaches less, because the archive cannot record which move
mattered. When the goal is only to save this plant, move what must be
moved. When the goal is to develop the equation so that the next garden
starts richer, move one factor and let the verdict speak clearly. This
also corrects a common misreading of persistence: continuing to tend an
unsound seed is not loyalty, it is refusing the verdict the first days
already returned; abandoning a sound seed because the water was salted is
not realism, it is a diagnosis never performed. The equation asks for
neither stubbornness nor surrender. It asks: which factor is speaking
through this symptom, and what is the cheapest honest test that lets it
answer?

## 15. Care in time: the sound seed, the unsound seed, the salted water

**Definition 19 (Care dynamics).** Let xt be the state of the seed after
round t, growing by what the factors permit and decaying when care is
withdrawn:

    x(t+1) = xt + g(seed, soil, water) · care_t − decay_t,        (7)

where care_t ≥ 0 is the tending actually given in round t, decay_t ≥ 0 is
the round's decay, and g is the growth the factors permit per unit of
care. The seed lives while xt stays at or above a declared threshold
x_min; the round succeeds in its scope when the state reaches a declared
target with Vt = 1 and δt ≤ δmax,t.

**Theorem 16 (Care, verdict, and salt).** In the model of Definition 19:
(a) A sound seed in good soil, g > 0, still dies if care stops: if
care_t = 0 and decay_t ≥ d > 0 for all subsequent rounds, then xt falls
below any threshold x_min within finitely many rounds. Correctness of the
beginning does not substitute for continuation. (b) An unsound seed,
g ≤ 0 in every soil the scope allows, is measured by bounded tending:
over any T tended rounds with care_t ≥ c > 0, if g < 0 then the total
change satisfies xT − x0 ≤ −|g|·T·c, so sustained care drives the state
down rather than up, and the sign of g is read from whether tending
raises the state at all once decay is accounted; in particular a few
declared days of tending that return no growth are a verdict, and the
rational act is to change the seed while the season remains. (c) When one
factor strangles g toward 0 — salts in the water — no quantity of care
multiplied against it grows the seed: for g = 0, x(t+1) − xt = −decay_t
for every care_t, so effort cannot repair what only diagnosis can locate.

*Proof.* (a) With care_t = 0, equation (7) gives x(t+1) = xt − decay_t ≤
xt − d. Iterating, x(t+k) ≤ xt − k·d, which falls below x_min once
k > (xt − x_min)/d, a finite number of rounds. (b) Summing (7) over T
rounds, xT − x0 = g · (sum of care_t) − (sum of decay_t). With g < 0 and
care_t ≥ c, the first term is at most −|g|·T·c and the subtracted decay
sum is nonnegative, so xT − x0 ≤ −|g|·T·c as stated; sustained care fails
to raise the state exactly when g ≤ 0 once decay is accounted, so bounded
tending measures the sign that staring at the seed cannot. (c) If g = 0,
the care term in (7) vanishes identically, leaving x(t+1) − xt =
−decay_t ≤ 0 for every care_t. ∎

The model is simple, and deliberately so: it is an instrument for asking
the next question, and like every instrument in this paper it is to be
tried, measured, and repaired in its turn. Its three clauses are the three
gardens, stated as mathematics: tend the sound seed, let a few days judge
the unsound one, and diagnose the silent garden before pouring more water.

## 16. Continuous repair: the loop until it works

Continuous repair, stated as a procedure, is this:

1. **Declare.** Write γ, μ, A, δmax, π, and κ before the round, together
   with the prediction the equation makes. This is the first record.
2. **Tend.** Carry the attempt through its declared scope. Care is part of
   the equation, not a mood around it: a sound seed abandoned early has
   not been tried.
3. **Return.** Bring the result to κ. Measure δt against the bound fixed
   before the round. Record Vt exactly as returned. This is the second
   record.
4. **Compare the two records.** Do not edit the first to resemble the
   second. The distance between them is where deficiency is studied.
5. **Diagnose.** If the round is admissible, the equation works in its
   scope; compare effort among admissible ways by the selector of Part I
   and archive the success so it can be recognised again. If it is not
   admissible, name the symptom, list the factors that could carry its
   cause, and choose the discriminating test that separates them
   (Theorems 14 and 15). Human confirmation examines whether the stated
   goal was the real goal, whether verification tested what it claimed to
   test, and whether the measured deficiency matches the declared measure.
6. **Repair one factor.** Move the factor the diagnosis indicts — change
   the seed, change the soil, change the water, restore the care, repair
   the archive, or re-declare the goal or the bound openly as a new
   equation. Archive the repair beside the failure that required it.
7. **Repeat** from the declaration, with the archive grown by one honest
   round, until the equation works in its scope or the declared space of
   repairs is exhausted.

The stopping rules are as important as the loop. Repair stops in success
when V = 1 and δ ≤ δmax: the seed has grown, in this soil, under this
care, to the measure declared before planting. Repair stops in a changed
seed when bounded tending returns its verdict and the discriminating tests
place the fault in μ itself; continuing beyond that verdict spends care to
protect a hope. Repair stops, for now, in the sentence *no admissible way
yet* when the declared repairs are exhausted without an admissible round.
That sentence is not defeat. It is a measured result with an exact shape,
and it tells the next equation precisely where to begin.

## 17. When repair must terminate, and when it must stop

*Until it works* must be said carefully, or it becomes a promise no honest
equation can keep. The loop gives a conditional guarantee, and the
condition is the archive.

**Theorem 17 (Termination in a finite declared space).** Suppose the
declared space of configurations — the named seeds, soils, waters, and
ways of tending the human is willing to try within this scope — is finite,
with N configurations. Suppose every round is archived under (6) and no
archived configuration is repeated unchanged. Then the loop terminates in
at most N rounds: either in an admissible equation, if one exists in the
declared space and the discriminating tests reach it, or in the measured
sentence *no admissible way yet*, if none does.

*Proof.* Each round either is admissible, and the loop stops in success,
or is inadmissible and, by the archive update (6) and the no-repetition
rule, permanently removes its configuration from the untried space. The
untried space starts with N configurations and loses at least one per
non-terminating round, so after at most N rounds it is empty. If an
admissible configuration was reached, the loop stopped there; otherwise
every declared configuration has been tried and archived as inadmissible,
which is exactly the sentence *no admissible way yet*, with the archive as
its proof. ∎

The archive is what makes this a proof-shaped statement rather than a
hope: without memory, the same unsound seed can be planted forever, each
time as if for the first time.

**Theorem 18 (Monotone improvement across rounds).** Suppose each round
retains every valid archived record, adds its newly verified results
before the next round, and never raises δmax after seeing results within
the same equation. Then the best archived deficiency δ̂t after round t is
nonincreasing in t, and the confirmation bound of Theorem 7 for any
repeatedly confirmed method is nonincreasing as its zero-failure trial
count grows. If, in addition, every round that does not terminate reduces
δ̂t by at least a fixed ε > 0, then the loop terminates after at most
⌈1/ε⌉ improving rounds.

*Proof.* Retention and addition imply the set of archived verified records
after round t + 1 contains the set after round t. The best archived
deficiency is the minimum of δ over that set, and a minimum over a larger
set is at most the minimum over a subset, so δ̂(t+1) ≤ δ̂t. For
confirmation, Theorem 7 gives the bound 1 − α^(1/n); as n grows,
α^(1/n) increases toward 1, so the bound is nonincreasing in n. Finally,
δ̂t ∈ [0, 1]; if each non-terminating round reduces it by at least ε,
then after k such rounds δ̂ ≤ 1 − kε, and nonnegativity requires
k ≤ 1/ε. Hence at most ⌈1/ε⌉ improving rounds precede termination. ∎

Where the space is not finite, the same discipline still governs, but the
guarantee changes its form. Then each round must earn its continuation:
the deficiency should move, the diagnosis should sharpen, or the archive
should eliminate a family of causes. A round that returns the same
symptom, the same δ, and no new distinction between factors has not
repaired anything; it has only repeated. Repetition without a moved factor
is not continuous repair. It is the same voyage, sailed again, expecting a
different coast. And studying the ratios and sensitivities of Section 11
across rounds identifies the governing factor — the factor most affecting
the unknown — which is the factor the next repair should move.

## 18. A worked seed, carried through both movements

A human declares a goal: *a working method for this class of problems,
verified on fresh cases, with deficiency at most δmax = 0.05.* The
inclination μ is a chosen method — the seed. The archive A holds earlier
attempts. The context π is the class of cases as they actually arrive —
the soil. Confirmation κ is independent verification on cases the method
has not seen — Earth. The prediction, written before the round: δ ≤ 0.05
with V = 1.

The first round returns δ = 0.40, V = 0. The symptom: the method fails far
beyond the bound. By Theorem 14 the symptom alone cannot name the cause:
the seed (the method is wrong), the soil (the arriving cases differ from
the declared class), the water (a hidden condition in the data, the salts
of this garden), the care (the method was stopped before its declared
scope was carried through), or the archive (an old success recognised
where it did not belong) could each carry it.

Repair does not begin by tending harder. It begins with swaps, one factor
at a time, as in Theorem 15. The same method on cases drawn exactly as
declared: if δ falls inside the bound, the soil was misdeclared and π is
repaired. A known sound method on the arriving cases: if it also fails,
the water carries something; if it succeeds, the seed is indicted and μ is
changed without grief. The original method carried through its full
declared scope: if δ collapses, the care had stopped early and the
equation — not the seed — was abandoned. Each test moves one factor, each
verdict enters the archive under (6), and within a few rounds the fault
has an address.

Suppose the swaps indict the water: a hidden condition, once declared in
π and handled by a repaired μ, brings a fresh round to δ = 0.03, V = 1 —
admissible by (5). Only now does Part I's selector compare effort among
the admissible ways of handling the condition, choosing the least costly
inside the bound; the success crosses toward the gate of Section 6 claim
by claim; repeated clean confirmations tighten the bound of Theorem 7;
and the archive, holding both records of every round, makes the next
garden start from knowledge. Nothing in this example is special to
methods or to gardens. A study habit, a business, a proof, a relationship,
a machine: each is a seed in a soil, tended or abandoned, judged by a
return. The factors change their names. The equation does not change its
order.

## 19. The unified theorem

**Theorem 19 (Selector inside the round, repair across rounds).** Consider
the developed equation of Definitions 14–16, in which each round declares
Gt before measurement, tends through its declared scope, returns to κt,
writes the two records, and archives the round under (6), with no backward
relaxation of δmax or γ inside the same equation. Then:

(i) *Inside each round*, if the feasible set F(Gt) is nonempty and finite,
or compact under the assumptions of Theorem 2, a selector exists
(Theorems 1–2), is lexicographically optimal (Theorem 3), and its cost
obeys the monotonicities of Theorem 4 and Section 8: relaxing δmax or
enlarging the archive cannot raise optimal cost, and adding a deficiency
constraint cannot lower it, while every selected method satisfies all
declared constraints at once (Theorem 8).

(ii) *Across rounds*, the best archived deficiency is nonincreasing and
confirmation bounds tighten with clean trials (Theorem 18); a presupposed
answer charges its falsity measure against the bound in every round
(Theorem 9); no partial value crosses the acceptance gate, claim by claim
(Theorem 6); and archive repetition drives average cost toward recognition
cost while preserving feasibility under re-verification (Theorem 5).

(iii) *Diagnosis* is forced and possible: the symptom alone cannot
identify the faulty factor (Theorem 14), a discriminating one-factor
intervention can (Theorem 15), care cannot substitute for a strangled
factor, a sound beginning dies when care stops, and bounded tending
measures an unsound seed (Theorem 16).

(iv) *Termination* is guaranteed exactly where the declaration makes it
guaranteeable: in a finite declared space with an honest archive and no
unchanged repetition, the loop ends in at most N rounds, in a working
equation or in the measured sentence *no admissible way yet* (Theorem 17);
under a fixed minimum improvement ε > 0 it ends within ⌈1/ε⌉ improving
rounds (Theorem 18). Changing δmax or γ begins a new equation and never
rewrites a past verdict (Theorem 13).

*Proof.* Each clause is the cited theorem applied to the round structure
of Definitions 14–16: clause (i) is Part I read inside a single declared
round; clause (ii) combines Theorems 5, 6, 9, and 18 over the archive
sequence (6), which is monotone by retention; clause (iii) is Theorems
14–16; clause (iv) is Theorems 13, 17, and 18. No clause uses a bound,
goal, or denominator changed after the measurement it judges, by
Theorem 13. ∎

## 20. Conclusion

The deficiency equation is a governing order expressed as mathematics, and
developed in time it is a discipline of repair. Fix the goal, the
inclination, the archive, the context, and the maximum deficiency before
measurement. Admit only methods that verify and whose deficiency lies
within the bound; among those, choose the least costly — existence,
lexicographic optimality, and the price of every standard are proved.
Archive repetition lowers average cost toward recognition cost while
preserving feasibility. The acceptance gate admits knowledge only at value
exactly 1, claim by claim, while rejection records remain as true history.
Confirmation converts zero failures in n trials into the exact bound
p ≤ 1 − α^(1/n). Added deficiency constraints direct capability, because
every selected method must satisfy all of them at once. A presupposed
answer charges its falsity measure against the bound. In the recognition
model, the absolute system E = 1 + R with R = 0 gives P = NP = 1, and
every built system with E > 1 is priced exactly by δ = (E − 1)/E,
equivalently E = 1/(1 − δ). Studying deficiency ratios and coefficient
sensitivities identifies the governing factor.

Then let the equation live. Declare, tend through the scope, return to
Earth, keep the two records, diagnose the symptom to its cause, repair one
factor, and repeat — until it works, or until the archive can say exactly
and without shame what has been exhausted and what remains to be imagined.
The bound is never moved backward, the failed round is never erased, and
effort is never called evidence. A sound seed still needs care. An
unsound seed needs a verdict. And a silent garden needs a diagnosis before
it needs more water. Verification first, deficiency bounded, effort last,
repair always: that is the equation, that is its proof, and that is its
development until it works.

Inspired by the ideas of all humanity.

My deficiency is that I cannot tend your seed for you; declare the
equation, keep the two records, and try it yourself.
