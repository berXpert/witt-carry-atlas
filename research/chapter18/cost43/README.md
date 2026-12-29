# A uniform window for restarting the minus comparison

Cycle 43 · base `1b3f59581c2189e2aa73400ba966b4a021628b6a` ·
[Forecast](prediction.md)

At 57 units a direct restart at **21 units** reproduces the
[earlier 19-unit result](../cost42/README.md) on all 64 last words.
A local order identity explains why this works and gives a test
for future restarts without computing every nonlinear correction.
The [59-unit alternating family](../delay15/README.md) gives the
inclusive **lower bound 354166638747178**. Sufficiency is open.

## Exact first possible error scale

Use the [ordinary pullback](../cost37/README.md#a-depth-bound-independent-of-the-census)
after the division suffix has been absorbed in a terminal linear
functional. Number rows $15+2i$ by i. Let $(x_i,y_i)$ be the
nonzero row of polynomials in dilation F acting on the two
midpoint arrays at that row. Write
$$
 u_i=\min(\nu_F x_i,\nu_F y_i),\quad
 L_i=5+i+u_i,\qquad
 H_i=5+i+\min(\nu_F x_i,1+\nu_F y_i).
$$
The [pair bounds](../cost30/README.md#corrections-through-twice-the-first-cutoff)
put the first possible contribution from the nonlinear error
produced at i at offset $3^{H_i}$. This refers to a bound before
cancellation. For **every ordinary step**
$$
 H_i=L_{i-1}+1,\qquad L_i-L_{i-1}\in\{0,1\}.
$$

Divide out the common F power. The preceding row is
$(Fx+p(1+w)x+pFy,wx+Fy)$, with p the normalized first letter
and w the second multiplier. If $x_0$ is nonzero then at least
one constant survives. Otherwise $y_0$ is nonzero. Both constants
vanish but the next coefficients are
$p((1+w)x_1+y_0),wx_1+y_0$. Their simultaneous vanishing would
give $x_1=y_0=0$. Thus the minimum valuation rises by exactly
one in that case, proving both identities.

**Restart rule.** From exact row-r data, all later ordinary
corrections vanish strictly below $3^{L_r+1}$. Reading each
input through offset $3^{6+r}-1$ suffices there because
every dilation is at least $3^{u_r}$. At equality include
precisely the candidate errors for which $L_{i-1}=L_r$ and
the input endpoints. Only the leading weights on tied sides
are required. This assumes the terminal model and inherited
precision are valid through the requested index. A division
with extra direct terms must be treated separately. No
nonvanishing at the boundary is guaranteed.

At 55 units the [last inputs](../cost36/README.md#the-last-boundary)
have $r=0,u_0=6$, so the boundary is 531441. The first hit
is 729 later. At 57 units the longer restart below has $r=3$,
$u_3=5$ and boundary 4782969. The distinction explains why
restarting can move a difficult cancellation inside a certified
window. To seek the next restart at 59 units, propagate the
rows first, choose the earliest r with adequate $L_r$ and
check its direct ghost cost against the number of distinct
prefixes. A long stretch of constant L can prevent a saving.

## Independent calculation on the last 64 words

[The replay](restart.py) uses the frozen words and direct
[ghost rows](ghost.cpp). It imports no previous route generator.
For normalized sign $\ell=2$, branch $g=2$, depth zero, expanding
the [terminal functional](../cost32/forms.py) gives
$2X+(1+2F+F^3+F^5)Y$. Propagate each basis column through
the remaining pairs, then apply this polynomial. Eleven pairs
and five terminal dilations need only degrees zero through 16.
Read from absolute degrees 177147 and 295245 at row 21.
The common integer accelerator is safe at length 21 with two
outputs since $314929\cdot3^{48}<2^{128}$ and
$26\cdot3^{24}<2^{64}$.

The first L values from row 21 are 13,14,14,15 for every
word. Thus only the first correction into row 23 can enter at
the boundary. The check verifies its side and dilation directly.
For digits a,b and updated second constant v its coefficient
before route weighting is $-b((Y_1+a\ell X_1)^2+va X_1^2)$,
where the subscript denotes sparse slot one. The [four rows](restart.txt)
give 16 words each. Thirty-two have first hit 1595052 with trit
2, the others 4782969 with trit 1. Earlier positions are tested
by summing all active dilations, including at zero. Positions
outside these supports vanish by the restart rule.

## Audit and limitations

[Scale checks](scale.py) recompute lower-envelope crossings for
the four affine comparisons of the [57-unit ledger](../cost42/README.md#scale-comparison).
In units of $T=3^{r-3}$, where r now counts alternating pairs,
the crossing lists are 972, then 243 and 324, then 81 and 108,
then 729 and 972. They check the endpoint shifts, the strict
ordinary and mixed-derivative margins, gap budgets and the
restoration inequalities for each depth. For 55 and 57 units
the independently derived derivative tables match the previous
records. All recorded minus cutoffs and resolved hits fit their
caps, and the latest positive plus hits are 1003833 and
1594323. The [output](scale.txt) includes the next numerical
windows. At 59 the comparison budget is 18640349407750 and
the last depth 15 again has bounds 1084 and 1214 below 1458.

This audit shares the terminal equation, pair-window estimates,
integer ghost engine and stored upstream censuses. It does not
independently derive the original ghost inequalities, prove the
tie exclusions from scratch or rerun the exhaustive upstream
enumerations. The conditional status of the 57-unit comparison
is unchanged. At 59 units the numerical margins alone do not
supply the sparse descent or the two arithmetic scans.

## Replay

From here with C++17, GMP, pkg-config and Python 3.9+.

~~~sh
set -eo pipefail
d=$(mktemp -d)
python3 -B scale.py | diff -u scale.txt -
c++ -O3 -std=c++17 ghost.cpp $(pkg-config --cflags --libs gmp) -o "$d/ghost"
cut -c1-21 ../cost41/pending.txt | LC_ALL=C sort -u | "$d/ghost" >"$d/rows"
python3 -B restart.py "$d/rows" | diff -u restart.txt -
~~~
