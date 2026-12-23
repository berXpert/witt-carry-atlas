# 13.18 · Root degree and a coefficient test without a degree bound

Astra Lean · `codex/lean-13-18` · fetched base `e1b743182bff06769c4e661ed84961404f71afc1`

The [Lean results](Degree.lean) give an alternative to proving a sublinear polynomial bound. At a detecting prime $p$, suppose an integral polynomial $f$ annihilates the discrepancies for **all primitive directions** and $\sum_e |f_e|<p$. If $f'(1)$ is a 3-adic unit, then the prediction is exact at this level. There is no degree restriction. A weaker hypothesis on a single residue class of exponents gives a partial precision bound. We have no construction of such a family at unbounded precision for the actual elliptic unit.

## Degree laws

Write $m=3^r$ and let $D_r=3^{d_r}$ denote the [Kummer root degree over the strict division field](../density/README.md#density-from-the-root-degree). Here $d_r$ denotes an exponent of three, distinct from the pole denominator. We assume the arithmetic inputs of [Pole.Data](../poleformal/README.md), including the signed comparison $2k_r\equiv u b_r\bmod m$ with $b_r$ a unit. We also assume `Tower.order`, the identification of the root degree with the order of the relative Artin action. Equivalently the two actions agree after raising to $3^a$ exactly when $d_r\le a$. The [density count](../inert/README.md#exact-density-of-successful-tests) and the root-degree formula give this under the generator-independence comparison.

At a full-order strict witness the discrepancies at primitive coordinates are precisely the primitive $D_r$-th roots of unity. Indeed the exponents are $(b_r-k_r)x$ for all units $x\bmod m$. Thus the least degree $P_r$ of a nonzero polynomial vanishing on this entire set is 1 if $D_r=1$, and $2\cdot3^{d_r-1}$ otherwise. These arithmetic and finite-field interpretations are external. Lean uses this formula for `Tower.primitive`.

* `saving` gives $d_r\le r-n$ if and only if the first $n$ scalar trits agree, for $1\le n\le r$. If agreement fails by level $n$, `missed` gives $d_r=d_n+r-n$ for all $r\ge n$. Both $D_r$ and $P_r$ then triple at every step by `triples`.
* `Saving` for a sequence $F$ means that for every positive $n$ some $r\ge n$ satisfies $F_r\le3^{r-n}$. This is exactly little-o of $3^r$ along some unbounded sequence, since the witnesses have $r\ge n$ and one may pass to a strictly increasing subsequence. `root_criterion` and `polynomial_criterion` show this condition for either degree is equivalent to $u=2$.

## Arbitrary-degree annihilators

Fix a level and an integral polynomial $f(X)=\sum f_e X^e$. Suppose it vanishes at all primitive discrepancy values in a detector field of characteristic $p\ne3$. If $D_r=3h>1$, then
$$
 (X^h-1) f(X)\equiv 0\bmod (p,X^{3h}-1). \tag{1}
$$
Indeed every $3h$-th root either is primitive or is killed by the first factor. The roots are distinct. Thus the product is divisible by $X^{3h}-1$ in the field, which also forces its monic remainder over the prime field to vanish.

In coefficient language (1) says that for any binary mask $w$ of period $3h$,
$$
 p\mid \sum_e f_e\big(w(e+h)-w(e)\big).
$$
One direction follows by folding exponents modulo $3h$, and the reverse by choosing single-class masks. Lean starts at this coefficient condition (`Masked`). The hypothesis `Kills` requires it only when $d_r>0$ because the proof argues by excluding nontrivial degrees. It is a necessary condition for annihilation, vacuous if $D_r=1$. It does not by itself certify that $f(1)=0$.

Put $M=\sum_e |f_e|$. For $M<p$ the displayed differences vanish over the integers by `distance` and `rotate`. For any binary mask of period $h$, partition its sum into three parts according to $\lfloor e/h\rfloor\bmod3$. The parts are equal by rotation. Hence the sum is divisible by three (`balanced` and `divisible`).

**Low exponent digits.** If some coefficient of the reduction of $f$ modulo $(3,X^{3^j}-1)$ is nonzero, then $d_r\le j$. Otherwise the corresponding mask of period $3^j$ has period $h$ and its sum would be divisible by three. This is `low`. For $j<r$, `arbitrary_degree` certifies $r-j$ scalar trits. An unbounded sequence of such gaps suffices by `sparse_family`. The exponent restriction concerns only one folded coefficient, even for polynomials of degree far larger than $3^r$.

**Derivative test.** If $3\mid h$, the masks $e\equiv1,2\bmod3$ each give sums divisible by three. If $h=1$, the same two sums are equal. Either way $f'(1)=\sum_e e f_e$ is divisible by three. Thus `slope_test` forces $D_r=1$ if $3\nmid f'(1)$, and `slope_family` forces $u=2$ from such witnesses at unbounded levels.

**Several detectors.** `combine` permits the same integral polynomial at coprime detector characteristics by combining the mask conditions with Bézout witnesses. The mass may then be smaller than the product of characteristics even when it exceeds each one. The strict cutoff matters. At mass $p$, `sharp` exhibits $pX$, whose derivative is a unit modulo three but which vanishes everywhere modulo $p$. A low term count alone also fails. For example $X^{3^r}-1$ has mass two and always annihilates the values, but its derivative is divisible by three and all the relevant folded coefficients are zero.

## Finite evidence and reproduction

`ninth_residues` checks $51145^{256}\equiv41848$, $41848^{23204}\equiv28030\equiv(-2)^{16013}\pmod{59049}$ and $20\cdot16013\equiv5332\bmod19683$. Given the pole action 28030 and the [supplied exponent](../ninth/replay.txt) $k_9=16013$, `ninth` proves $D_r\le 3^{r-9}$ for every $r\ge9$. This is a fixed saving. Lean checks neither the source of the numerical inputs nor the arithmetic hypotheses of the degree identification.

Run from the repository root with the pinned toolchain.

```sh
sh research/cyclotomic/degreeformal/check.sh
```

The runner compiles the supporting 13.16 file in a temporary directory and checks 26 results with warnings treated as errors. The main Lean library is unchanged.
