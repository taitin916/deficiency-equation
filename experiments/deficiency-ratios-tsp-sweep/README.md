# How Close Is Close Enough? — Deficiency Ratios, TSP, and the Sweep

Every real system works with less than perfection. The question is never
whether there is a deficiency; it is how much deficiency was permitted,
declared before the work began, and whether the result stayed inside it.

These two experiments measure that question directly. Instead of asking
only "did it solve?", they ask "how close did it come, at each permitted
ratio?" — 0%, 0.01%, 0.1%, 1%, 5%, 10%, 25%, 50%, 67%, 90% — so the
reader can see where closeness is cheap, where it is expensive, and
where no permitted ratio saves the method.

## TSP and delivery at 0.01%

896 equation cases checked against the exact optimum. 661 reached a
deficiency of at most 0.01%, and every one of those 661 reached the
exact optimum itself: deficiency 0%, efficiency 100%. No case fell in
the narrow band above zero and up to 0.01%. On distance TSP at n=10/12,
566 of 768 cases succeeded (73.70%); on delivery time at n=10, 47 of 48
(97.92%). The band being empty is itself a finding: at this scale the
method either arrives or it does not, and "almost" is rarer than the
ratio suggests.

Full report: [tsp/REPORT-AR.md](tsp/REPORT-AR.md)

## The ratio sweep

7,308 recorded cases across SAT, UNSAT, TSP, knapsack, subset-sum,
graph colouring, exact cover, and Sudoku, each re-targeted at every
ratio. For decision problems the deficiency is bounded effort,
`1 − reference operations / operations`, with a wrong or incomplete
judgement at 100%. For optimisation problems it is the value gap from
the exact optimum. Effort is counted in declared operations, not wall
time, and the source session of every row is named in the data.

Full report: [sweep/REPORT-AR.md](sweep/REPORT-AR.md)

## How to read these numbers

A success at a ratio means the case's deficiency was at or below that
ratio. The ratio is fixed before measurement, not chosen after seeing
the result — that is the whole discipline of the equation. Where a
method fails at every ratio, the record says so beside the successes,
at the same size.

---

# ما مقدار القرب الكافي؟ — نسب القصور وTSP والمسح

كل نظام حقيقي يعمل بأقل من الكمال. السؤال ليس هل يوجد قصور، بل كم
كان القصور المسموح، معلنًا قبل بدء العمل، وهل بقيت النتيجة داخله.
هاتان التجربتان تقيسان ذلك مباشرة: TSP والتوصيل عند 0.01% حيث وصلت
661 من 896 حالة، وكلها إلى الأمثل الدقيق نفسه؛ ومسح النسب عبر 7,308
حالة في ثماني مسائل من 0% إلى 90%. النسبة تُثبَّت قبل القياس لا بعده،
والفشل مسجل بجانب النجاح بنفس الحجم.

قصوري أنني لا أستطيع أن أجرب هذا عنك، فجرّبه بنفسك.
