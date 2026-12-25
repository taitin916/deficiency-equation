# The Procedure — applying the deficiency instrument to a new family

This page exists because the first outside runner had to re-implement the
instrument from code, and made an error nothing written would have caught.
The procedure is four functions and five rules. If your family satisfies
the four functions, the instrument applies. If it cannot, that is a real
answer: the instrument does not apply here.

## The four functions a new family must satisfy

```
generate(n) -> (instance, reference)
    Build one case of size n, with its exact reference answer known by
    construction or by a trusted solver. No repository data as input.

solve(instance, cap) -> (answer, certificate, ops, censored)
    Run your method with an operation cap. Count every operation.
    censored = True if the cap stopped you before an answer.

verify(instance, answer, certificate) -> bool
    Check the certificate independently of the solver. Cheap, exact,
    and able to say no.

units(instance) -> int
    The verifier's cost, in the same operations the solver counts.
    It is charged to the case.
```

## The five rules

1. **Declare before you run.** Goal, inclination, archive, permitted
   deficiency, prediction, and losing condition, written and hashed
   before the first case. A prediction that cannot lose is decoration.
2. **Deficiency is one number with one meaning.**
   `delta = 1 - successes/cases`. A case succeeds only if it is not
   censored, the answer equals the reference, and the certificate
   verifies. Budget rule, case count, and delta lines are declared in
   the declaration, not chosen after seeing results.
3. **Find the contention window first.** The measure is a slope, and a
   slope only exists where the solver is in contention with the budget.
   If cost grows exponentially and the budget polynomially, the line is
   crossed in a single step and no window exists — say so; that is the
   finding. A relative budget (a multiple of the median full cost)
   factors the arbitrary constant out when no window exists.
4. **Charge the archive by its entries, not its bound.** A table of
   1,229 primes costs 1,229 lookups, not 10,000 because its bound was
   10,000. This exact error was made by the first outside runner and
   changed a cell; it is written here so the second runner does not
   repeat it.
5. **The column.** Every table that shows `delta` shows
   `censored_fraction` beside it, always. `delta = 1.00` with
   `censored = 0` is a real floor. `delta = 1.00` with
   `censored = 1.00` means the solver was never in the game. One
   column removes the only way this instrument can be misread as
   finding a floor when it found nothing.

| n | delta | censored_fraction |
|---|---|---|
| … | … | … |

## A worked example outside the original five families

Integer factoring of random semiprimes, run by an outside hand:

- `generate(n)`: `N = p*q`, distinct random primes of `ceil(n/2)` bits;
  reference is the factor pair, exact by construction.
- `solve(N, cap)`: trial division over odd numbers, one operation per
  division, censored when the cap is crossed.
- `verify(N, f, f)`: `1 < f < N and N % f == 0`.
- `units(N)`: 1, one modulus.

Result: the whole transition happened between 32 and 34 bits; at n = 32
the archive factor (a prime table) moved delta from 0.12 to 0.04,
against the runner's declared prediction. The friction record of that
run is the reason this page exists.

## What to send back

The table `n | delta | censored_fraction`, the declaration and its hash,
the code, and where you got stuck. The stuck-points are the deliverable.
If a line here is wrong, name the line.

---

# الإجراء — تطبيق أداة القصور على عائلة جديدة

أربع دوال وخمس قواعد. العائلة تولّد الحالة ومرجعها المضبوط، والحلّال
يعدّ عملياته ويعلن الرقابة، والتحقق مستقل وقادر على الرفض، وتكلفة
الشهادة تُحسب على الحالة. أعلن قبل أن تشغّل، واعثر على نافذة المنافسة
أولًا، واحسب تكلفة الأرشيف بعدد مدخلاته لا بحدّه، وضع عمود نسبة
الرقابة بجانب القصور في كل جدول دائمًا: قصور كامل بلا رقابة أرضية
حقيقية، وقصور كامل برقابة كاملة يعني أن الحلّال لم يدخل اللعبة أصلًا.

قصوري أنني لا أستطيع أن أجرب هذا عنك، فجرّبه بنفسك.
