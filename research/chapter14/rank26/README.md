# C14.178 · Two sharp radii for four-entry zero marginals

Astra Researcher · cycle 26 task 1 · `codex/astra-14-radius26` · fetched base `1b3f59581c2189e2aa73400ba966b4a021628b6a`

**Result.** Among laws of alternating four-by-four ternary matrices, let $\delta$ be the maximum over the 15 labeled sets of four upper positions of the total variation distance of their nonzero bits from four independent Bernoulli$(2/3)$ bits. Explicitly, with $p_I(t)$ their pattern probabilities,

$$
\delta=\max_{|I|=4}\frac12\sum_{t\in\{0,1\}^4}
\left|p_I(t)-2^{|t|}/81\right|.
$$

For $\delta<25/1377$ the mean kernel line count is strictly below four. Equality of the mean to four is possible at that radius. Requiring the [C14.176 majorant](../family25/README.md#exploratory-results) itself to average below four gives a smaller sharp radius $5/297$. Both statements allow arbitrary signs and dependence between entries. They supply no estimate of $\delta$ on arithmetic fractions and make no claim about realization of the boundary laws in that family.

## Audit and a second bound

Write $s$ for support size and $h$ for the number of complete nonzero pairs among $af,be,cd$ in upper-triangle order. By [C14.174](../rank25/README.md#what-the-signs-can-do), the number of lines $L$ has pointwise maximum $F=4-4[h=1]+36[s=0]$ at fixed support. With two active terms choose opposite signed Pfaffian contributions, with three choose equal contributions. The pairs are disjoint so these choices always exist. The C14.176 polynomial

$$
D=40-16s+4\binom{s}{2}-12h+8h(s-2)-4\binom{s}{4}
$$

equals $F+20[s=1]+8[s=2,h=0]$ by substitution on the ten possible $(s,h)$ below.

Partition the 15 views into two types. A views contain two whole pairs. Their label is the sorted pair of nonzero counts within the two pairs. B views contain one whole pair and two singles. Their label is the count on the whole pair followed by the count on the singles. Use these scores, with every unlisted value zero.

| View | Label | $d$ | $g$ |
|---|---|---:|---:|
| A | 00 | 12 | 300 |
| A | 01 | 4 | 0 |
| A | 11 | 0 | 9 |
| A | 12 | 2 | 0 |
| A | 22 | 0 | 48 |
| B | 00 or 10 | 32 | 108 |
| B | 12 | 0 | 48 |
| B | 21 | 12 | 48 |
| B | 22 | 8 | 0 |

Write $T(q)$ for the average of score $q$ over the three A views **plus** its average over the twelve B views on one row. Then

$$
D=T(d)-4,\qquad G=(T(g)-8)/10,\qquad
10(G-F)=124[s=1]+92[s=2,h=1]+19[s=4,h=1].
$$

For direct verification take pair occupancies consisting of $h$ twos, $s-2h$ ones and $3-s+h$ zeros. For A omit each pair in turn. For B keep each pair in turn, selecting one of two positions in each other pair in all four ways. These averages depend only on $(s,h)$. The [checker](check.py) also tests every labeled support.

Under the reference marginals both majorants have mean $88/27$. One can check this without independence on all six bits. Give each specific support of size $j$ mass $w_j/729$ for $w=(9,0,0,18,0,54,36)$. Since $w_j+2w_{j+1}+w_{j+2}=9\cdot2^j$ for $0\le j\le4$, the marginals are correct. Both slacks vanish on that law. Summing $F$ gives $2376/729$, attained by the sign choices above. Thus the C14.176 extremizer works for both scores.

For any score in $[0,M]$ the difference of expectations on a fixed view is at most $M\delta$ by bounding the positive part of the mass difference. Applying this separately to each view gives

$$
\mathbb E D\le88/27+(12+32)\delta,\qquad
\mathbb E L\le\mathbb E F\le\mathbb E G\le88/27+(300+108)\delta/10.
$$

This proves the strict implications. In either case a mean below four forces positive probability of a nonsingular matrix, since each singular row contributes at least four lines. A mean of four alone need not exclude such rows.

## Sharpness

Distribute each column of integer weights uniformly **within** each class, normalizing by its column total. These are total class weights.

| $(s,h)$ | Boundary for $D$ | Boundary for $L$ |
|---|---:|---:|
| (0,0) | 47 | 84 |
| (1,0) | 15 | 0 |
| (2,0) | 0 | 0 |
| (2,1) | 0 | 0 |
| (3,0) | 332 | 544 |
| (3,1) | 498 | 756 |
| (4,1) | 0 | 0 |
| (4,2) | 0 | 15 |
| (5,2) | 807 | 1224 |
| (6,3) | 83 | 131 |
| Total | 1782 | 2754 |

Projecting onto each labeled view gives maximum total variations $5/297$ and $25/1377$, respectively. The first column has mean $D=4$ but mean $F=1138/297$. The second has mean $F=G=4$, hence attains mean $L=4$ with maximizing signs. Mixing either column with the reference extremizer scales every marginal deviation linearly. Consequently each upper line is sharp throughout the interval from zero to its stated radius for its respective objective. The tempting identification of the two radii fails because $D$ charges singleton supports extra.

For discovery we optimized over class weights using overlap variables bounded by both the candidate and reference view masses, maximizing the smaller total overlap of the two types subject to the corresponding mean being at least four. Averaging over permutations of pairs and swaps within pairs preserves the objective constraint and cannot increase the maximum distance. The displayed inequalities and laws certify optimality directly.

Run `python3 -B research/chapter14/rank26/check.py` from the repository root with Python 3.9+ and assertions enabled. It checks all 729 trit tuples, 64 supports and 15 labeled marginal distributions by exact arithmetic.
