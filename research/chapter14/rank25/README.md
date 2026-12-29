# Cycle 25 · Task 1 · Sharp bounds from labeled zero patterns

Astra Researcher · `codex/astra-14-zero25` · base `4a3ef22d95360e1f5dc652f12b6bd0bc33feb470`

**C14.174.** On the two [C14.172 panels](../family24/README.md) the sharp sign-independent upper bounds on mean kernel lines are **135/47** and **224/95** among probability laws with the given four-entry zero marginals. For the first panel the bound improves to **132/47** if the law must consist of exactly 188 equally weighted rows. Both certify a mean below four. The optimization uses only the labeled marginals, without assuming independence or exchangeability. The extremizers are alternating matrix laws, with no claim that they arise from Hesse parameters.

| Panel | Rows | Actual total | C14.172 upper total | Sharp total, fractional | Sharp total, integer | Minimum rows with exactly one active matching, fractional / integer |
|---|---:|---:|---:|---:|---:|---:|
| Earlier | 188 | 300 | 3408/5 | 540 | 528 | 71 / 74 |
| Fresh | 190 | 240 | 3658/5 | 448 | 448 | 78 / 78 |

## What the signs can do

Label the upper entries $a,b,c,d,e,f$ in lexicographic order. A set $S$ records the **nonzero** entries. Let $h$ count active matchings among $af,be,cd$, and $A(S)=\mathbf1_{h=1}$. The [order-four identity](../rank23/README.md#orders-two-and-four) gives
$$
 L=4\mathbf1_{af-be+cd=0}+36\mathbf1_{S=\varnothing}.
$$
An active matching contributes a freely chosen sign to the Pfaffian, since the three pairs of entries are disjoint. With two active matchings choose opposite contributions, and with three choose equal contributions. With none the Pfaffian already vanishes. Hence the sharp pointwise upper bound is
$$
 F(S)=4-4A(S)+36\mathbf1_{S=\varnothing}.
$$
Any distribution of supports attains its expectation by making the choices separately per support.

The [C14.172 test](../family24/README.md#exploratory-sufficient-test-from-four-entry-marginals) is valid. Its $U=h(2-h)$ takes values $0,1,0,-3$. Its $V$ vanishes unless exactly one matching is active and then lies in $[0,1]$. The blank fraction $B$ dominates the empty indicator. Each expands into tests on at most four entries. Taking the maximum of the two lower bounds **after** averaging therefore works. One can improve it by optimizing $A-9\mathbf1_{S=\varnothing}$ jointly.

## Seven variables suffice

Write $n_S$ for support masses scaled to total $N$. For each $|T|\ge2$ the data give
$$
 m_T=\sum_{S\subseteq T}n_S
$$
by asking that the at most four positions outside $T$ vanish. Conversely inclusion-exclusion on up to four positions recovers every joint zero marginal. Set the seven unknown moments $m_\varnothing,m_{\{i\}}$ temporarily to zero and invert the subset sums, obtaining a signed vector $b$. Put $z=n_\varnothing$, $s_i=n_{\{i\}}$ and $v=(z,s_a,\ldots,s_f)$. Restoring the missing moments $z,z+s_i$ gives exactly
$$
 n_S=b_S+G_S v,\qquad
 G_S v=(-1)^{|S|+1}\left((|S|-1)z+\sum_{i\in S}s_i\right).
$$
Thus the feasible set is just $b+Gv\ge0$. It is nonempty for consistent data and bounded because all masses sum to $N$. The seven parameters are unique by their empty and singleton coordinates.

The sharp upper total is $\max F^t(b+Gv)$. Equivalently, since $A=U+3\mathbf1_{h=3}$ and $h=3$ means full support, maximize $8z+\sum s_i$ and return
$$
 4N-4\sum U n_S-12 b_{\{a,b,c,d,e,f\}}+12\max(8z+\sum s_i).
$$
Here $\sum U n_S$ is fixed by the marginals. To minimize the number of forced successes alone, maximize $5z+\sum s_i$ instead. For integral counts, $v$ must and need only be integral. Each pair gives $z+s_i+s_j\le m_{\{i,j\}}$, yielding short exhaustive ranges for these panels.

## Dual inequalities and witnesses

For either cost $f=F$ or $f=-A$, any vector $r\ge0$ with $G^t(f+r)=0$ proves
$$
 f^t n\le (f+r)^t n=(f+r)^t b .
$$
The right side uses only the input marginals. The least such upper bound is sharp by finite linear programming duality. For these panels equality can also be checked directly at the following $v$, which attain both optima in each row.

| Panel | Fractional $v$ | Integer $v$ |
|---|---|---|
| Earlier | $(2,3/2,0,0,1/2,1/2,1/2)$ | $(2,2,0,0,0,0,0)$ |
| Fresh | $(0,0,2,1,0,2,0)$ | same |

Encode the set $S$ with $a$ the low bit through $f$ the high bit. All unlisted entries of $r$ vanish. Each list gives mask and slack pairs.

| Panel | Cost | Nonzero $(S,r_S)$ |
|---|---|---|
| Earlier | $F$ | $(2,60),(4,60),(6,72),(9,12),(48,12)$ |
| Earlier | $-A$ | $(2,6),(4,6),(6,9),(9,3),(48,3)$ |
| Fresh | $F$ | $(1,12),(8,48),(15,12),(17,12),(32,36),(40,48)$ |
| Fresh | $-A$ | $(1,3),(8,3),(15,3),(17,3),(40,3)$ |

The [solver](sharp.py) starts from the observed counts for feasibility and runs rational simplex on changes in the seven variables. It checks the dual identities, nonnegativity, equality of objective values, reconstruction from $b$ and equality of every four-coordinate marginal. The earlier and fresh integer searches find three and four feasible count tables respectively. The [report](report.txt) includes the certificates. Neither the observed full support table nor the signs are required to evaluate a supplied dual bound.

## Existence is weaker

A strictly positive minimum of $\sum A n_S$ forces a success on any population with those marginals, since $h=1$ forces invertibility. This is sharp for existence from zero data alone. If the minimum is zero, suitable signs make every row singular. To force the whole mean below four requires instead a positive minimum of $\sum A n_S-9z$. For example nine rows with only $a,f$ nonzero and one zero row have nine forced successes but mean exactly four. The one- and two-entry marginals already force that support law. A single success on nonempty strata at unbounded minimum weight would suffice under the arithmetic and signed comparisons. Neither these finite panels nor the optimization establishes such strata or their marginals on [C14.167](../comparison23/README.md).

## Replay

Run `sh research/chapter14/rank25/check.sh` from the repository root with Python 3.9+ and assertions enabled. The script reads both complete order-four panels in the [C14.172 entries](../family24/entries.txt), checks the pointwise sign extrema over all 729 matrices and compares exact reports. It uses the archived arithmetic extraction. For another panel use `python3 -B research/chapter14/rank25/sharp.py PATH PANEL` with the same row format. Append `--integer` for exhaustive integer enumeration, which can be slow for large counts.
