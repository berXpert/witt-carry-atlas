# Where the ratio 5/3 branches

Research argument at place zero, conditional on the Chapter 20 carry and ordinary-tail lemmas. This review uses the same source formulas as Returns-35 §1. It has no Lean status.

Start with a low-first word 0^k aa0cd, where a,c,d are signs and k≥0. Add 000 and then m≥0 further zeros. The normalized ordinary deficit is

    C(m) = 135·3^m − 24 − 6δ − 12m.

| Relation | δ | C(0) | Oriented example |
|---|---:|---:|---|
| c differs from a | 0 | 111 | 11021 or 11022 |
| c=a, d differs | 1/9 | 331/3 | 11012 |
| c=d=a | 1/3 | 109 | 11011 |

The slope is identical in all three families. Two sign comparisons determine the intercept. The four words before reflection are the two possible sign extensions of 1101 and 1102. Their reflections include 22011 and 22012, the two extensions of 35.

## The local cancellation

For k≥1, leading zeros give strict Z as in Returns-35. After the first sign let x be the new first coordinate and E its discrepancy. In the old unit with first coordinate u, the scalar formula gives x=−a u²+O(6), E=u⁵+O(6). Thus E²=ζx⁵+O_x(11/2), ζ=−a. The next tie and zero give H=E+O_x(3). After c,d the first pair Y,J has orders 9 and 15 in x units by [coupled §3](https://github.com/berXpert/witt-carry-atlas/blob/main/research/chapter20/tree/astra-zero-memory/coupled.md). Write θ=J³/Y⁵. Its leading coefficient is −cζ=ca. The first correction has x-order 1 if c≠d and 3 otherwise. Indeed the denominator uses Y=x⁹+(c−d)H⁴+O_x(12), with first correction βx¹² when c=d. The numerator's relative corrections start at 9/2 or later. The fifth power retains either denominator correction.

In Y units the rooted even spread is at least 3/2. In the incoming G calculation the odd spread after c is ≥27/2 and the even spread ≥15/2 in x units, so after d the even spread is ≥27/2 and the odd spread ≥45/2. Thus K=Y³+O_Y(9/2), L=J³+O_Y(15/2) in slots two and three. Appending a zero gives Z=Y+J, I=K−YJZ=Y³+O_Y(11/3) and slot two L+O_Y(9). The next zero's slot one is

    L − ZI(Z+I) + O_Y(9) = Y⁵(θ−1) + O_Y(17/3).

The sign determines whether the leading order survives. In the cancellation case divide the x-gap by 9 to obtain δ. The relative error 2/3 exceeds both positive gaps.

## Tail and precision review

Use b=4+δ in the two-zero table of Returns-35. At the only tied minimum replace order 5 by 5+δ. The remaining orders after two zeros are 9,15,27,45,81,135 in slots two through seven. The h=4 critical carry in Zero-rays-35 then gives D₆=243+6b after the third zero. With R₆=135 and R₇=243 this gives the asserted intercept. The slot-five contact now requires precision beyond 87+δ. The script checks the stricter bound 88, the comparison inequalities through slot 42 and the h=5 entrance for the earlier infinite induction. The k=0 case uses the direct entry table with the same Witt floors.

I reran the three nonboundary comparisons in raytest184.py. In that proof D₂≥9/2 follows from cubing the first positive even-root difference, and the stronger slot-five contact above 87 is needed separately from the slot-four contact. The nonboundary estimate b=min(4,3a−1) alone would predict intercept 111 for every row here. The tied case shows why the next coefficient is essential.

## Reproduction

Run `python boundary.py` in this directory. The stored direct rows cover every k in {0,1,2} and both two and three trailing zeros, using all eight oriented words. The precision is 5200. Only uncapped required entries are used. The calculation uses the original integral ghosts, independent of the δ-based predictions. For a fresh comparison, set SRC to the extracted Chapter 20 replay folder containing pr.cpp and long.cpp, then run

```sh
g++ -O3 "$SRC/pr.cpp" -lgmpxx -lgmp -o /tmp/atlas-pr112
/tmp/atlas-pr112 0 5200 < words.txt | cmp - direct.txt
```
