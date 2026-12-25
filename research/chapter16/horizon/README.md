# 16.23 · How far ahead can we predict the first failure?

Base `94dd9270a0558b475373962fcfa8e431b7ed8221`.
For two fixed prefixes of length eight, **every positive odd horizon**
has an explicit continuation ending in a first failure. This is a
research proof conditional only on the written amplification argument
and the finite arithmetic certificates below. The horizon theorem has
not been formalized in Lean.

A generation is one appended digit on a single path. At w compare the
ordered pair of child orders with the reversed pair on its digitwise
negative. At a tie the orders differ within the pair. A first failure
is a mismatch at a tie with none on any proper prefix. Determining the
label by direct traversal of a length-n target requires its child
orders at n+1. We count the distance to the target.

## A choice at every other digit

Start with one of the following states. The sign opposite 1 is 2.

| Prefix z | Exit digit c | Initial delays m, M |
|---|---|---|
|12211111|1|426, 411|
|12221121|2|423, 433|

Choose a nonnegative integer k in advance. Repeat the following choice
k times, then exit by appending the current c.

1. Append the two digits **−c, c** to z.
2. Change c to **−c**.

The first failure occurs exactly $2k+1$ digits after the starting
prefix. Its depth is $162\cdot3^k$. Its child of sign c has order
twice the depth. The delayed orders on the two sides are

| Start | Representative | Negative | Signed gap |
|---|---:|---:|---:|
|12211111|$426\cdot3^k$|$411\cdot3^k$|$-15\cdot3^k$|
|12221121|$423\cdot3^k$|$432\cdot3^k+1$|$9\cdot3^k+1$|

For example the first prefix can exit with 1 now, or append 21 and
exit with 2, or append 21 then 12 and exit with 1. These failures lie
on different branches. Continuing forever gives a periodic tail with
no failed prefix. This also shows why the starting prefix alone cannot
specify a single inevitable failure time.

## Proof of first occurrence

Use the [amplification theorem](../amplify/README.md) with
$z=vh$, $X=A(z)$, $Y=B(z)$, $r=\operatorname{ord}A(v)$ and delayed
response $E=A(z,c,-c)$. Write $O(j)$ for terms of order at least j.
The [seed check](seeds.py) verifies the initial hypotheses at $r=54$
and reversal at every prefix through z on both sides. It computes
the auxiliary coordinate by the zero identity and recovers m directly
from X,Y below degree $9r$. No later observations are required.

Amplification gives the claimed exit orders and recurs with
$r'=3r$ and $m'=\min(3m,16r+m)$ on each side. In particular
$7r<m<9r$ persists, since both candidate orders exceed $21r$
and the minimum is at most $3m<27r$. The two exits have unequal
delays at every stage. What remains is to check the path that skips
each earlier exit.

At $v'=z,-c$ the depth is $3r$ and the child with sign c has
order $6r$ by amplification. For the other child the unit identities
give, in characteristic three,

$$
\begin{aligned}
E &= X^3+cY^2+X^2Y+O(8r),\\
A(z,-c,-c) &= X^3+cY^2-X^2Y+O(8r)\\
 &= E + X^2Y+O(8r).
\end{aligned}
$$

Indeed $B(z,\pm c)=X^3+O(8r)$ and the squares are those of
$Y\mp cX^2$. Now $X^2Y$ has order $7r$, strictly below m.
The skipped exit therefore has orders $6r,7r$ in the corresponding
signs on both sides. At $z'=z,-c,c$ the orders of A and B are
$6r,9r$, so both children have order $9r$. This proves exact reversal
at **both** intermediate vertices. Induction proves first occurrence.

The strict inequality at $7r$ matters. An equality could cancel the
coefficient used in this argument. The proof also applies to any other
matched amplification seeds with this strict bound on both sides,
reversing proper prefixes and distinct exit delays at every stage.

## Extension to the internal-zero family

The [four gap-18 pairs](../sixgaps/README.md) satisfy precisely this
stronger bound. At $r=324$, both 2484 and 2502 exceed $7r=2268$
and are below $8r=2592$. Both delays triple indefinitely. Their proper
prefixes passed the [length-13 census](../predict/results.txt).
Consequently, starting at 12220220, first append any of
1112, 1122, 2211 or 2221. The initial exit digits are 2, 2, 1, 1
respectively.
The same choices above now give first failures after $5+2k$ digits
from 12220220, with signed gap $18\cdot3^k$. This extension follows
from the seed checks and induction. It was not part of the two frozen
length-19 and length-21 tests.

## Recorded tests

[Forecasts through 19](forecasts.txt) were fixed at
`3ac65f8ff6a516cca56dea5f714bf053ae3e60b2` before the length-19 run.
The [two extensions](extra.txt) were fixed at
`3cdc6d109b167a6757e5d2ee223b70fabc13a51a` before the length-21 run.
The first check used precision 105000, the second 315000. All proper
prefixes reversed exactly. The four new endpoints matched in full.

| Start | Horizon | Target | Delays | Gap |
|---|---:|---|---|---:|
|12211111|11|1221111121122112212|103518, 99873|−3645|
|12221121|11|1222112112211221121|102789, 104977|2188|
|12211111|13|122111112112211221121|310554, 299619|−10935|
|12221121|13|122211211221122112212|308367, 314929|6562|

The [traversal](path.cpp) uses integer residual ghosts independently
of the forecast recurrence. It widens the earlier scanner to 64-bit
residues and GMP coefficient slots. A slot has room for the bound
$n^{e-1}M^e$ for an e-th power of n coefficients bounded by M.
The largest modulus is $3^{24}$ and $320000\cdot3^{24}<2^{64}$.
The [checker](verify.py) tests all 14 paired paths at odd horizons
one through thirteen, including the previously known shorter endpoints.
It can use the smaller per-path cutoff one past the predicted maximum.
See [replay](../../../CHECKS.md#cycle-seven).

These are selected paths. No success rate over all words of length
19 or 21 is inferred. See [early recognition](../early/README.md)
for the separate question of locating a dangerous subtree without
specifying the future digits.
