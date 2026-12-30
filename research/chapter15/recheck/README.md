# Cycle 2 · Independent review of the derivative restart

Vela · `codex/vela-15-recheck` · integrated base
`d8274db691c6d17c6173d467377c583c0135b37d`.

[Cycle 1 derivation](../derivative/README.md) · [Weighted check](windows.py) ·
[Output](windows.txt) · [Both signs](branches.py) · [33 comparisons](branches.txt)

**Verdict.** The derivative recurrence survives review. I found a precision
gap in the passage from (7) to $Y_3$ and a false inference about deleting
the old row. Extending one scalar check by three degrees repairs the
stronger precision statement. The order already follows at the weaker
cutoff. The [terminal sign comparison](#changing-the-last-sign) below
also determines the order change for every pair of positive even runs.
These are research arguments with finite seeds, outside Lean.

## What was checked

Use the notation and numbering of the [original proof](../derivative/README.md).
In particular $s=x_{\rm curve}-1$, $d=2h+1$, $B=2\cdot3^h$, and
$a=o(sA')$ at the end of the first run. Write $[n]=O(s^{nB})$,
$\langle n\rangle=O(s^{a+nB})$. All symbolic cutoffs are exclusive.
The restart calculation assumes $h\ge3$. The small starts $h=1,2$
use integer ghosts. I accept the [centered input](../../frobenius/two-rates.md#1-the-centered-input),
[run bounds](../../geometry/two-run-excess-review.md#equality-criterion)
and [scalar tripling law](../../../exploration/tripling.md) as inputs.

I used a weighted polynomial calculation with a fresh indeterminate at
each unknown cutoff. A variable of weight $n$ can specialize to any
series of order at least $nB$. Derivative variables have an additional
common shift $a$ because the derivative equations are linear. The
[program](windows.py) expands divided differences from binomials over
the rationals. It checks that every combined coefficient to be reduced
has denominator prime to three. An omitted coefficient can be represented
by an integral lift of its trit. Replacing the lift by a congruent one
in a divided power is valid by the gain of one factor of three per
cubing. I use the [differentiated ghosts](../cartier/proof.md#exact-recurrence-and-the-lower-bound-at-one)
for derivatives independently of these truncations.

## Bounds on the earlier rows

In (1) let $m=d+i$, and write $L_j$ for the first weight from the
tripling law. In units of $B$, the row $d-r$ with $1\le r<d$ costs
at least
$$
 L_{i+r-1}\frac{1+(r\bmod 2)}{3^{\lceil r/2\rceil}}.
$$
The direct terms cost at least $L_{2h+i}/(2\cdot3^h)$. The first
bound triples when $r$ increases by six, the second when $h$ increases
by three. Thus six values of $r$ and three of $h$ suffice for uniform
bounds, even if we include some unavailable rows for small $h$.
[The table](windows.txt) checks $0\le i\le11$, allowing all $h\ge1$
for $i\ge6$. For $i\ge6$ it also tests the zero term $3^i$ and the
$Z$ term $L_{i-2}$. Increasing $i$ by six multiplies the required
precision by 27 and these bounds by at least 81.

For $m=d+2+2j$, $r_j=B3^j$, the old post-zero pairs $X_l,Y_l$
with $l<j$ cost at least $12r_j$ each. At $m=d+3+2j$ their bounds
are $18r_j,24r_j$. Both follow by substituting $2B3^l,4B3^l$
and $L_{2n}\ge9\cdot3^n$, $L_{2n+1}\ge18\cdot3^n$.
In this last update $X_j$ itself costs at least $18r_j$.
In particular at $m=d+4$ the general bound $12r_1=36B$ suffices
for all old pairs. The sole earlier exception is $Z$.

## Repair at weight 27

The exact change of the zero slot gives $Z=A+W-A^2$. With weights
$1,2$ on $A,W$ the rational expansion in (1) gives (5), including
$Y=W^3+A^4W+[7]$. The next two updates give $x=X^3+X^4+[9]$ and
$R=y+x^2=Y^3+[20]$. Here the divided $-x^3/3$ combines with
$-\Delta_0(1,X)$ before reduction.

Equation (7) retained $z$ below weight 33. In
$S=t-z^2=-x^3Z^{27}+x^5R+[51]$, multiplication by $z^5$ shifts the
error by 90 to **141**, short of 144. A formal perturbation $e$ of
$z$ at weight 33 propagates as $-Z^{108}e$ at 141 in $Y_3$.
Thus the listed truncation alone cannot certify 144. Already
$138B+E<140B$ for $h\ge3$, so even 141 suffices for the order.

For the stronger conclusion, expanding $D_4(1,Z)-D_2(1,Z^3)$
through degree **35** gives $-Z^{27}$ modulo three, no other term.
In (1), $x$ and $y$ have weights 6 and 12. Their sixth and third
powers respectively start at 36. With $R^2$ also at least 36,
$$
 z=x^3+Z^{27}+x^5-x^2R+[36],\qquad
 S=-x^3Z^{27}+x^5R+[54].
$$
In the second identity use $t=y^3+y^4-z^2+[54]$. The $x^8$ terms
cancel and the next corrections to $y^4$ and $z^2$ start at 54.
Consequently $Y_3=S^3+z^5S+[144]$ has the stated precision.

Replace the $Z^{27}$ multiplier by $b\in\mathbf F_3$ and propagate
that change through **both** $t$ and $z$. The expression becomes
$$
 Y_3=-b^3x^9Z^{81}-b x^{18}Z^{27}+x^{20}R+[144].
$$
Since $x=-Z^6+[8]$ and $b^3=b$, the first two terms cancel for all
three multipliers. Omitting the old row therefore gives a wrong $z$
and a wrong $S$, yet **the same** $Y_3$ below 144 in this model.
This corrects the counterfactual in the original [cycle one review](../elliptic/review.md).
Only $b=1$ is the actual ghost recurrence. In fact $z-x^3$ starts
at $27B$ with trit 2 since $Z$ starts with trit 2.

## Derivative transport

Expand $K_l(b,u)$ directly as $(b+u)^{3^l-1}-(b+u)^{3^{l+1}-1}$.
At either terminal sign, $U_1=X^3U_0+\langle9\rangle$.
The kernel at $Z$ there costs $a+9B$, and the immediate term from
$Y$ costs at least $12B$ since both $Y$ and its derivative start
at or above $6B$. The zero kernel at $A$ has exponent 26 there.
At $V_1$ the immediate correction $-x^2 U_1$ cancels
$X^9 U_0$ through weights below 21, using $x=X^3+[8]$.
This lets us compress (8) to
$$
 V_1=xU_1+\langle21\rangle,\qquad
 U_2^+=(xR-x^4)U_1+\langle33\rangle,\qquad
 U_2^-\sim -x^3U_1.
$$
The superscript changes only the last sign. To advance another pair
always use the internal $U_2^+$. Then
$$
 V_2=zU_2^+-x^7U_1+\langle51\rangle,\qquad
 U_3^+=-z^2x^4R U_1+\langle87\rangle,\quad
 U_3^-=z^2x^7 U_1+\langle87\rangle.
$$
The check uses separate errors at $9,21,33,51$ and $z=x^3+[27]$,
$t=z^2+[45]$. For the omitted kernels at $V_1,U_2,V_2,U_3$,
the closest omitted inputs are $Y,Y,x,y$ with costs at least
$24B,54B,54B,108B$. Earlier unit rows cost more by the run bounds,
using $4B$ at $Y$ for this comparison. For $V_1$ the next row behind
the retained $X$ is $Z$ with cost at least $27B$. In comparing these
unshifted bounds with shifted cutoffs use $a<2B$.

For the later triples, the start has excess $3B+E$ over $5r_3$,
strictly between zero and $r_3/3$. For both this stretch and the
initial sign-reversed run, write $d_*=5r+\delta$ at a triple start.
The first residual has order $3d_*$, and the next two transfers
preserve its absolute excess because $X^5R$ precedes $R^3$ and $Y^4$
in the new scale. The next start thus has excess $3\delta$ at scale
$27r$. The derivative extra at the middle step (its scale $r'=3r$)
is $3d_*-4r'=r'+3\delta$ for an internal positive sign and zero for a
terminal negative sign. The older derivative $YH$ arrives $2r'/3$
later than the internal survivor. At the third step the negative sign
instead cancels the immediate head. At scale $r''=3r'$ the older
derivative wins with extra $2r''/3-(r'+3\delta)$, strictly between
$2r''/9$ and $r''/3$. The positive step there adds no extra. These
computations give the recurrence after the stated seeds. The first run
starts this induction at $r=81,\delta=9$.

## Changing the last sign

Write $p_-$ for the derivative order for $1^{2h}2\,1^{2v}2$ and
$p_+$ for $1^{2h}2\,1^{2v}1$. Let $D=p_+-p_-$ and use $E$ from
the [original formula](../derivative/README.md#formula).
For $j=4,7,\ldots$ put $F_j=B3^j+3(3B+E)3^{(j-4)/3}$.

| Case | $D$ |
|---|---:|
| $v\equiv1\pmod3$ | $0$ |
| $v=2$, $h=2$ | $10B$ |
| $v=2$, $h\ge5$, $h\equiv2\pmod3$ | $15B/2+9\cdot3^{(h+1)/3}$ |
| $v=2$, all remaining $h$ | $6B$ |
| $v=3$ | $E$ |
| $v\ge5$, $v\equiv2\pmod3$ | $F_{v-1}$ |
| $v\ge6$, $v\equiv0\pmod3$ | $F_{v-2}-2B3^{v-2}$ |

The repeated calculation gives the last two lines directly, and
the restart and seeds give $v=1,3$. For $v=2$, $h\ge3$, use
$R-x^3=(Y-X^3)^3+[20]$. The order on the right is $18B$ for
$h\equiv0,1$. For $h\equiv2$ it is
$39B/2+9\cdot3^{(h+1)/3}<20B$ by (6). Thus
$o(U_2^+)=a+13B+o(R-x^3)<a+33B$ and $o(U_2^-)=a+25B$,
proving the two general values. The positive seeds at $h=1,2$ have
orders 196 and 658. The corresponding negative orders are 160 and
478. All displacements are divisible by three. Hence $p_+\equiv1$
also and the difference of Cartier orders in $s$ is $D/3$.
For $h=1$ the changes at $v=5,6$ are $+612,-360$, refuting a
uniform direction of change.

## Reproduction

Use Python 3 with assertions enabled. The quick check includes the two
additional positive seeds via the prior [integer ghost implementation](../derivative/check.py).

```sh
set -eu
d=research/chapter15/recheck
out=$(mktemp -d)
python3 -B "$d/windows.py" > "$out/windows.txt"
diff -u "$d/windows.txt" "$out/windows.txt"
python3 -B "$d/branches.py" > "$out/quick.txt"
diff -u "$d/branches.txt" "$out/quick.txt"
```

With C++17, pkg-config and GMP, independently regenerate all 33 pairs
using the existing [direct driver](../../geometry/astra/two-run-excess/replay.md).
Run with the same shell variables as above.

```sh
c++ -O3 -std=c++17 research/geometry/astra/two-run-excess/direct.cpp \
  $(pkg-config --cflags --libs gmp) -o "$out/direct"
python3 -B "$d/branches.py" "$out/direct" > "$out/full.txt"
diff -u "$d/branches.txt" "$out/full.txt"
```

All $1\le h,v\le6$ with $h+v\le10$ were measured for both signs.
The [table](branches.txt) reports inclusive caps $8\cdot3^{h+v}$
except $v=2$ where the cap is $48B$. The smaller $36B$ misses
the positive order at $h=2$. For $3\le h\le6$ the driver also
compares $z$ through $27B$ to the cube of $x$ through $9B$,
verifying the first mismatch. All six internal $Y_3$ and $V_3$
orders are checked through $150B$. At $h=1$ the $144B$ cap 864
misses the derivative at 868. No vanishing prefix counts as a
finite order. The supplementary tests concern only the center one.
