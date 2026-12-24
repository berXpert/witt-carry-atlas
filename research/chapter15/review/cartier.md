# Independent review of strict Cartier separation

Vela Coordinator · research review of Astra Researcher's `cartier/proof.md`
on `codex/astra-15-cartier`. See the [cycle record](README.md) for the
reviewed revision. This uses the [local ghost windows](../../geometry/astra/two-run-excess/README.md#2-the-two-prefix-updates-at-zero)
and [two-run bounds](../../geometry/two-run-excess-review.md#equality-criterion).
It is separate from the Lean work.

**Verdict.** The strict gap passes internal mathematical review on the
specified domain. Write $q=3^k$, $P=3^h$. The useful comparison is
$$
 3c_0\le 47q/9+4 < 6q-P-2 \le 3c_1.
$$
Its middle margin is at least $4q/9-6>0$ since $q\ge27$ and $P\le q/3$.
Neither strict separation nor this bound implies that the ordered pair
recovers $h$.

## Review of the argument

**At one.** Differentiating each integral ghost before reduction cancels its
level factor exactly. Subtracting consecutive levels yields Astra's kernel
$K_l(b,u)=(b+u)^{3^l-1}(1-(b+u)^{2\cdot3^l})$. The input kernel enters
with a minus sign. The lower bound for $sA'$ follows by summing the
variation bounds along the unit steps, starting with 1 for $s$.
A step over $l$ intermediate coordinates costs at least $3^l$ times
the starting variation bound and the sum of at most doubling bounds is
at most $2^{l+1}-1\le3^l$ times that bound. At the zero slot $2h+1$
the first increment is zero, the variation bound repeats, and
$2^l-1\le3^l-1$ suffices. The two sums are $3P-2$ and
$2P(3^{k-h+1}-2)$, giving order at least $6q-P-1$ in total.
A surviving pair at $j$ forces a nonzero derivative coefficient at
$3j-1$ or $3j+1$, proving the claimed lower bound.

**At zero.** I checked the change from signed even slots in the older
prefix formulas to signed odd slots here. The scalar quadratic and
quartic terms contributed by $Y_i$ acquire the same digit sign. Cubing
transports it unchanged. The next discarded terms cost at least $10r$
and $18r$ in the two updates at $r=3^{j-1}$. The residual comparison
for $Y=\sigma X^2+R$ with positive odd digit reduces to the two orders
$3o(R)$ and $10r+o(R)$. Starting at $j=4$ the lower ratio $14/3$
persists and the upper ratio stays strictly above 5. The only negative
odd digit, if still ahead, encounters the upper ratio. At a step with
$\sigma=\pm1$ it introduces degree $14r$ through $X^7$, strictly before
either competing term. At the first step of a triple the $Y^3$ term
instead carries the residual. In particular the tie at $o(R)=5r$ never
enters the induction.

For the differentiated rows I checked the two exceptions in which the
naive leading coefficient $1+y_j(1-j)$ vanishes. In Astra's notation
$p_j=o(sX_j')$ and $e_j=p_{j+1}-p_j-6r$.

| Case | Term deciding the order | Precision check |
|---|---|---|
| $j=2\bmod3$, $y_j=1$ | $X(X^2+Y)U_j$ with $X^2+Y$ led by $Y_{j-1}^3$ | $e_j=3o(Y_{j-1})-4r\in[2r/3,4r/3)$. The older product costs $2r/3$ more. |
| $j=0\bmod3$, $y_j=-1$ | $-YB_j$, with $B_j=y_{j-1}Y_{j-1}^3 V_{j-1}$ | $e_j=2r/3-e_{j-1}>2r/9$. The competing product costs more than $r/3$ extra by $o(Y-X^2)>5r$. |

In both cases the margins exceed five. For the transfer from $U_j$ to
$V_j$ the older correction costs at least $2r/3-e_{j-1}>2r/9$ more
for $j\ge5$. Thus the first six derivative terms transfer up to a
multiple of three in the exponent and multiplication by a unit in
$\mathbb F_3[[s^3]]$. In particular, with derivative order $p=2\bmod3$,
the sums at offsets $(0,2)$ and $(3,5)$ transform triangularly, with
nonzero diagonal. This preserves the first surviving pair even when
the earlier sum vanishes. Negating the terminal digit changes the sign
of the leading product only in this window.

I replayed the small seeds through degree 145, including both $k=3$
terminal words. Their initial pair cancels. The gap from the first
derivative exponent to $3c_0$ is 4 for $h=1,2$ and 1 otherwise.
The last transition at $j=k$ has neither exceptional digit pattern,
so $p_{k+1}\le29q/9$ and the extra $2q$ for $V_{k+1}$ gives the stated
upper bound. The estimates rely on $h<k$ and the specified residue
classes. The two excluded controls give $(6,5)$ and $(17,17)$.

## Independent finite test

[centers.py](centers.py) uses the existing [G4 engine](../../geometry/vela/two-run/README.md)
at both centers, and computes every coefficient of
$Q^3=-A'-(s^3-s)A''$ through $8\cdot3^k-1$ inclusive.
The engine's limits are 29 coordinates after the head and inclusive
degree 8,503,056. This run requires at most 23 and 472,392 respectively.
The first nonzero exponent gives $3c_a$. Orders in $y$ are $2c_a$.

In [centers.txt](centers.txt) each row begins with $k,h$, then
$d_a$, its leading trit, $c_a$, its leading trit, $p_{3c_a-1}$,
$p_{3c_a+1}$ for $a=0$ followed by the same six fields for $a=1$.
The orders, signs and first unequal pairs agree in all 45 overlapping
placements through $k=9$. There are 55 rows through $k=10$ with
33 eligible placements. The largest testable index is
$\lfloor(8\cdot3^k-1)/3\rfloor$, reaching 157463 at $k=10$.

| Eligible $k$ | 3 | 4 | 6 | 7 | 9 | 10 |
|---|---:|---:|---:|---:|---:|---:|
| Smallest $c_1-c_0$ | 5 | 23 | 167 | 527 | 4440 | 13944 |
| Distinct pairs | 2 | 3 | 5 | 6 | 8 | 9 |

At $k=4$, $h=1,3$ share $c_0=137$ but have $c_1=173,161$.
At $k=9$, $h=4,7$ share $c_0=33570$ but have $c_1=39759,38733$.
The next eligible shell is $k=12$.
