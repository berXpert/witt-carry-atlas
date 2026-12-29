# RR21 · Parameter charts from the raw carry coefficients

Base `04b68cb1bff8db31a2722dd879b0a0328184b9a5`.
The [raw check](check.py) uses the [RR5 silent histories](../../rr5/ghost/README.md)
and the integer ghost executable via [RR6](../../rr6/decoder/check.py).
It checks 56 pairs of series through absolute degrees 6588 and 10962.
It reads no transformed observations. We derive the following chart
counts before testing the shorter cut. The argument assumes the RR5
selection and the correctness of the raw ghost computation.

## Substitution formulas

Use offsets about 6561 and 10935. Write $A_j,B_j$ for raw coefficients
and $U_j,V_j$ after the same substitution $f=et(1+\alpha t+\beta t^2+\cdots)$,
where $e=\pm1$. All coefficients are ternary. At both cuts $x=U_{-2187}$
and $s=V_{-2187}$ are signs. Here are all the negative entries in
offset order $-2187,-729,-243,-81,-27$.

| Type | U | V |
|---|---|---|
| Grid | $(x,-x,x,0,0)$ | $(x,0,x,0,0)$ |
| Special | $(x,0,0,x,0)$ | $(x,-x,x,x,0)$ |
| Mixed | $(x,0,x,0,x)$ | $(s,-x,0,x,s)$ |

These entries are unchanged. At offset $-d$ the exponent n is even
and the first possible shift is d by Frobenius. Its contribution to
the origin is the raw coefficient times $(n/d)\alpha$. Summing gives
$V_0=eB_0$ throughout and $U_0=eA_0$ plus $-x\alpha,x\alpha,0$ on
the three rows respectively. The only later contribution of negative
entries through offset 27 is from $-27$ on the mixed row. Both
quotients $n/27$ are 2 modulo 3, so the contribution at 27 is
$(x,s)(2\beta+\alpha^2)$. Neither origin can shift in this range.

For either series, a positive part supported on 9,18,27 with raw tuple
$(a,b,c)$ transforms to
$$
(a,\ eb+a\alpha,\ c+a\beta-eb\alpha).
$$
Indeed the exponents at 9 and 18 divided by 9 are respectively 1 and
2 modulo 3. The binomial coefficient of order two at 9 vanishes.
The formula also applies to the sum of aligned positive parts when
their sum has this support. The exponent difference 4374 is even
and divisible by 2187, so the two substitution multipliers agree
through the entire cut.

## Grid, depth 32808

The raw check verifies $s=x$, $B_0=0$, $B_3=-x$, $A_0-B_6\ne0$.
The aligned positive sum has tuple $(x,-B_6,-B_9-x)$.
Since $V_3=-x$, $V_6=eB_6-x\alpha$ and
$V_9=B_9-x\beta-eB_6\alpha$, the transformed sum is
$(x,-V_6,-V_9-x)$. Also $U_0-V_6=e(A_0-B_6)$ ranges over both signs.
For either sign, $V_6,V_9,\ldots,V_{3+3m}$ range freely where
$m=8$ or 7 for cut 27 or 24. At step k the coefficient of $t^k$
in $f/(et)$ contributes to $V_{3+3k}$ with nonzero coefficient
$-x$ from the term at 3, fixing earlier entries. Terms later than 3
have stride at least three and cannot involve that parameter yet.
This triangular argument realizes $4\cdot3^m$ grid sites.

## Residual charts

All unlisted positive entries vanish. Initially work at 27.

* **Special, depth 32814.** Here $s=x$, $A_0=x$, $B_0=0$,
  $A_9=A_{18}=0$, $A_{27}=-x$, $B_9=x$, $x-B_{18}=2$.
  Thus $V_0=0$, $U_0-V_{18}=2e$, $V_9=x$, $U_{27}=-x$.
  The independent coordinates $V_{18},V_{27}$ have successive pivots
  x in $\alpha,\beta$.
* **Mixed.** Put $w=V_0$. We have $U_0=-sxw$ and $w=e$ at depth
  32805, $w=0$ at 32832 and 32856.
  * At $w\ne0,s=-x$ the raw entries satisfy $A_9=-x$, $B_9=x$,
    $A_{18}+B_{18}=0$, $A_{27}+B_{27}=-x$. Thus $U_9=-V_9=-x$,
    $V_{18}=-U_{18}$ and $V_{27}=-x-U_{27}$. The free coordinates
    $U_{18},U_{27}$ have pivots $-x$ and $-x+2x=x$ in
    $\alpha,\beta$ respectively.
  * In the remaining cases both series vanish at 9 and 18.
    The common motion at 27 makes $U_{27}$ free while preserving
    $D=V_{27}-sxU_{27}$. The raw check gives all labels
    $D\in\{0,x\}$ at $w\ne0,s=x$, and all three trits for each sign
    pair at $w=0$. These labels are independent of orientation.

The rows are disjoint by the negative entries and w. At 24 delete
both final entries. The D labels then coalesce, leaving all earlier
free coordinates unchanged. The following counts multiply the choices
of signs, observed orientation where present, labels and free trits.

| Piece | Cut 27 | Cut 24 |
|---|---:|---:|
| Grid | 26,244 | 8,748 |
| Special | 36 | 12 |
| Mixed nonzero w, opposite | 36 | 12 |
| Mixed nonzero w, equal | 24 | 4 |
| Mixed zero w | 36 | 4 |
| Total | 26,376 | 8,780 |

For the source take all $56\cdot2\cdot3^m$ history and parameter
trials. Later parameters cannot affect any chart. The dimension lost
by requiring constancy on fibers is 708,456 at 27 and 236,164 at 24.
Keeping the longer source even at 24 would instead give 726,052.
The zero-w mixed chart at 24 merges the two depths for every sign pair.

## Replay

From the repository root use the same compiled ghost binary as RR8.

```sh
set -eo pipefail
r=research/chapter19/rr21/carry
python3 -B "$r/check.py" "$ghost" | diff -u "$r/expected.txt" -
```

The [expected output](expected.txt) uses twelve raw label sets and
no enumeration of substitutions, within the million-case budget.
