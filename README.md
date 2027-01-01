# The Deficiency Equation

In 896 TSP and delivery cases checked against the exact optimum, 661
reached a deficiency of exactly 0% and 235 failed — and not one case
landed in between: no deficiency fell in (0, 0.01%], and the smallest
failure was 0.0165%. Across a sweep of 7,308 cases in eight problems,
moving the permitted deficiency from 0% to 0.1% changed the success
rate by at most 2.3 points in seven of the eight; moving it to 90%
changed it by 16.9 to 52.0 points. Every number is in
[experiments/deficiency-ratios-tsp-sweep/](experiments/deficiency-ratios-tsp-sweep/),
reproducible from its CSV files.

**Equation = Goal + Inclination + Archive + Deficiency + Confirmation**

معادلة القصور: المعادلة = الهدف + الميل + الأرشيف + القصور + التأكيد

This repository presents the deficiency equation on its own, with its
mathematical proof and the experiments that tried it. Nothing here depends
on accepting any other claim first. Try the equation on your own problem:
declare the goal, the inclination, the archive, and the permitted
deficiency before you begin; let confirmation be a real trial that can
reject; record what failed beside what succeeded.

## The proof

- [The Deficiency Equation and Its Mathematical Proof](DEFICIENCY-EQUATION-PROOF-EN.md) ([PDF](DEFICIENCY-EQUATION-PROOF-EN.pdf))
- Published open access (CC0) with a DOI: https://doi.org/10.5281/zenodo.25619713
- alphaXiv: https://www.alphaxiv.org/abs/2612.deficiency-equation-mathematical-proof
- [The Question Carries Its Scope](PAPER-EN.md) — the complementary paper: thirteen families read through the scope of the question.

## The procedure

[How to apply the instrument to a new family](PROCEDURE.md) — four functions, five rules, and the column: every table that shows delta shows censored_fraction beside it.

## The experiments

Each experiment declares its goal, inclination, archive, permitted
deficiency, and losing condition before it runs. Failures are recorded at
the same size as successes.

- [Deficiency ratios: TSP and the sweep](experiments/deficiency-ratios-tsp-sweep/) — how close is close enough: 661 of 896 TSP/delivery cases at 0.01%, all at the exact optimum, and 7,308 cases swept across eight problems from 0% to 90%.

## Calibration

[The Clock That Was Right Twice a Day](the-clock-that-was-right/) — an essay on calibration, human judgment, and the deficiency equation: a stopped clock is exactly right twice a day and a clock one minute slow never is, yet the slow one is the one you wrap. What a count of successes rewards, where accuracy resides once a slip of paper says "add one minute", what a second clock set from the same source cannot confirm, and an experiment for the reader against an ordinary second look.

## Truth from imagination

[The Deficiency Equation — Truth from Imagination](truth-from-imagination/) — an essay with a calculation anyone can repeat: five crates, ten loading plans, one that passes. The captain burns the nine failures; the clerk keeps both readings beside each, and the next morning the rejected plans carry the relation the winning plan cannot. A perfectly measured distance can conceal which way to move — keep the signed difference, and the side the crate sits on.

## The ship that returns to Earth

[The Ship That Sails into the Unknown and Returns to Earth After Every Voyage](the-ship-that-returns-to-earth/) — a philosophical paper: two harbours, the same ships and charts, and one custom changed on shore. What we expect on our return can influence what we dare to investigate; the return of a claim, the passage of a benefit into another life, and the return of the person who went looking each have their own witness, and one of them deserves a welcome even when the other two have yet to occur.

## Continuous repair until it works

[Developing the Deficiency Equation and Continuous Repair Until It Works](continuous-repair-until-it-works/) — a philosophical and mathematical paper: a sound seed in suitable soil still dies if the care stops, an unsound seed tended for a few days teaches changing the seed, and sometimes the fault is in one other factor only — the soil, or salts in the water. Declare, tend, return, keep the two records, diagnose the symptom to its cause, repair one factor, and repeat until it works.

## The proof and continuous repair, in one paper

[The Deficiency Equation, Its Mathematical Proof, and Continuous Repair Until It Works](deficiency-equation-proof-and-continuous-repair/) — a mathematical paper joining the two movements in one proof: inside a single attempt, verification and bounded deficiency first and least effort last; across attempts, declare, tend, return, keep the two records, diagnose the symptom to its cause, repair one factor, and repeat until it works.

## How to try it

1. Write the goal so that success and failure are both recognisable.
2. Name the inclination: which possibilities get an earlier hearing.
3. Open the archive: records, methods, verified results, and failures.
4. Fix the permitted deficiency before measuring, not after.
5. Let confirmation try the result in reality, with the power to reject.
6. Keep the record, including the lines that failed, and name the first
   line that fails when you find one.

---

# معادلة القصور

هذا المستودع يقدّم معادلة القصور وحدها، مع برهانها الرياضي والتجارب التي
جرّبتها. جرّبها على مشكلتك: أعلن الهدف والميل والأرشيف والقصور المسموح
قبل أن تبدأ، واجعل التأكيد تجربة حقيقية تستطيع الرفض، وسجّل ما فشل
بجانب ما نجح.

قصوري أنني لا أستطيع أن أجرب هذا عنك، فجرّبه بنفسك.

الورقة المكمّلة: [The Question Carries Its Scope](PAPER-EN.md) — ثلاث عشرة عائلة تُقرأ من نطاق السؤال (بالإنجليزية).

السفينة التي تعود إلى الأرض: [The Ship That Sails into the Unknown and Returns to Earth After Every Voyage](the-ship-that-returns-to-earth/) — ورقة فلسفية (بالإنجليزية، مع مقدمة بالعربية): ميناءان والسفن والخرائط نفسها وعادة واحدة تتغير على الشاطئ، وثلاث عودات لكل واحدة شاهدها.

الإصلاح المستمر حتى تعمل: [Developing the Deficiency Equation and Continuous Repair Until It Works](continuous-repair-until-it-works/) — ورقة فلسفية ورياضية (بالإنجليزية، مع مقدمة بالعربية): بذرة سليمة تموت إن توقفت الرعاية، وبذرة غير سليمة تعلّم تغييرها، وأحيانًا العيب في عامل واحد آخر — التربة أو أملاح الماء.

الإثبات والإصلاح المستمر في ورقة واحدة: [The Deficiency Equation, Its Mathematical Proof, and Continuous Repair Until It Works](deficiency-equation-proof-and-continuous-repair/) — ورقة رياضية (بالإنجليزية، مع مقدمة بالعربية): المختار داخل الجولة والإصلاح عبر الجولات، والتحقق أولًا والقصور محدود والجهد أخيرًا والإصلاح دائمًا.

Related repository: [P-vs-NP](https://github.com/taitin916/P-vs-NP) — the door: the thesis, the papers, and the closing essay.

---

## A note — ملاحظة

This is not an attempt to win any prize. This is an attempt to spread knowledge and benefit for humanity, and nothing more.

هذه ليست محاولة لكسب اي جائزة.. هذه محاولة لنشر العلم والمنفعة للانسانية وليس اكثر.
