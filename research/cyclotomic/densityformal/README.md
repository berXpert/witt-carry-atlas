# 13.17 · A density bound from complementary actions

Astra Lean · `codex/lean-13-17` · fetched base `93e8aaa5fd9a2f0eadaea4ba577f2d59802ed893`

[Density.lean](Density.lean) proves a finite counting theorem. **If $s$ distinct point coordinates yield at most $t$ distinct discrepancy values, then $s\le t\,3^r\delta_r$.** No individual observation has to be successful. A proof that $s/t$ is unbounded would establish $u=2$. We have no such estimate for the actual products.

## Arithmetic inputs and removal of neutral factors

Use [Pole.Data](../poleformal/README.md) with $m=3^r$, $r\ge1$. The inputs are compatible residues of $u$, the pole denominator $d_r$, the exponent $c_r$, the predicted unsmoothed exponent $b_r$ and the actual unsmoothed exponent $k_r$. Take
$$
 d_r^{c_r}\equiv(-2)^{b_r}\pmod{3m},\qquad
 3\nmid b_r,\qquad 2k_r\equiv u b_r\pmod m .
$$
These hypotheses come from the [strict numerator](../compatibility/README.md#a-single-reduced-denominator) and [signed projection](../strictnorm/README.md#a-vector-identity-at-every-level). They leave $u$ unknown.

For each coordinate $0\le x<m$ allow a different factorization $d_r=D_x e_x$ with $e_x^{c_r}\equiv1\bmod 3m$. This includes removal of any collection whose **combined** action is trivial. In particular one can excise all powers of any split witness prime $p\equiv1\bmod 3m$ dividing that denominator. Fix a common denominator lift for a sample. If using different strict lifts with the same action, replace their complementary actions by the common action modulo $3m$ before applying the theorem.

Define the discrepancy
$$
 R_x=(D_x^{c_r})^x/((-2)^{k_r})^x\bmod 3m.
$$
`remove` and `residual` show $R_x=1$ exactly when $m\mid(u-2)x$. More generally `cross` proves
$$
 R_x=R_y\quad\Longleftrightarrow\quad m\mid(u-2)(x-y)
$$
by cross multiplication with no field inversions. The identification with actual residue observations is external. For example in one [inert residue field](../inert/README.md#why-an-inert-prime-detects-the-full-exponent), write the point symbol as $\zeta_m^x$ with a common primitive root. The discrepancy symbol is $\zeta_m^{(b_r-k_r)x}$ under the global power identity and strictness modulo $m$. Equality of two such symbols is precisely equality of $R_x,R_y$ by the exact order of $-2$ modulo $3m$. Comparing raw elements from different fields without fixing compatible coordinates would not justify the collision hypothesis.

## Finite counts

Write $C_r$ for the number of successful coordinates. Under the [conditional Chebotarev count](../inert/README.md#exact-density-of-successful-tests), $C_r=m\delta_r$. The Lean argument counts coordinates, with no appeal to prime equidistribution in the proof.

* `threshold` proves $C_r>3^{n-1}$ if and only if $3^n\mid u-2$ for $1\le n\le r$. If $n$ digits match then all $3^n$ multiples of $3^{r-n}$ work. If digit $n+1$ fails, `sharp` gives exactly $3^n$ successes at all levels $r\ge n+1$.
* A `Sample` consists of distinct coordinates, their complementary factors and a labeling using $t$ possible labels. Equal labels must certify equal discrepancies. If $3^n\nmid u-2$, `separation` shows that same-label coordinates must coincide modulo $3^{r-n+1}$. Thus the label and the high $n-1$ trits determine the coordinate. `packing` makes this a finite injection, giving $s\le t\,3^{n-1}$ in `cap`.
* `density` proves $s\le t C_r$ without prior knowledge of the first missed digit. `force` proves agreement through $n$ whenever $s>t\,3^{n-1}$. `unbounded` turns the resulting family of bounds into $u=2$.
* `last_two` checks $709\equiv(-2)^{25}\bmod2187$ and $1786\equiv(-2)^{704}\bmod6561$. Given the [supplied level-seven inputs](../inert/replay.txt), `seven` gives $C_r\ge2187$ for every $r\ge7$.
* At level eight the [strict ladder](../triplication/strict.py) supplies $x=2954$, $a=5209$ and $X_2=11779$ from `exponent(8)`. The [pole formula](../compatibility/README.md#a-single-reduced-denominator) gives $d_8\equiv\pm2482\bmod19683$ and $c_8=3040$. `eighth_rational` and `eighth_action` check the arithmetic $11779^{256}\equiv2482$ and $2482^{3040}\equiv7270\equiv(-2)^{3670}$ modulo $19683$. Given that action and $k_8=3670$ from the [split computation](../density/replay.txt), `eight` gives $C_r\ge6561$ for every $r\ge8$. This constant alone is insufficient.

## A polynomial target at one prime per level

At a detecting prime as in 13.16, keep one primitive direction $T$ and vary $T$ by scalar units modulo $3m$. The point symbol for $B=3T$ runs through all $2\cdot3^{r-1}$ primitive values by bilinearity. The [global identity](../pole/README.md#global-direction-and-normalization) applies to all those generators. Thus one may work entirely over a single auxiliary residue field at each level.

Suppose that along an unbounded sequence of levels the actual discrepancy symbols for these generators satisfy a common nonzero polynomial of degree $t_r=o(3^r)$ over that field. Its distinct roots label the observations with at most $t_r$ labels. `primitive_samples` then gives $u=2$. The polynomial and the elementary root bound are external to Lean.

There is a sharp obstruction to an argument using only bounded precision. If $v_3(u-2)=h<r$, the primitive discrepancies range over all primitive $3^{r-h}$th roots. Indeed multiplication by $b_r-k_r$ has valuation $h$ modulo $3^r$. The minimal degree is then $2\cdot3^{r-h-1}$, attained by the cyclotomic polynomial. Any fixed $h$ permits linear degree with a small constant. A genuinely sublinear degree estimate would need arithmetic of the complementary divisor beyond the formal power identities.

## Reproduce

Run from the repository root with the pinned Lean toolchain.

```sh
sh research/cyclotomic/densityformal/check.sh
```

The runner compiles the 13.16 dependency in a temporary directory and checks 26 new results with warnings treated as errors. No project library files change.
