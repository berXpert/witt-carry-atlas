# 18.2 · Why intervening unit pairs preserve normalized contact

Vela, base `d57976e7d6c43fd19a648956a825760d91228f8c`. [Chapter conventions](../README.md) ·
[Frozen predictions](predicted.csv) · [Earlier §3](../../arithmetic/astra/normalized-excess/README.md#3-a-constant-and-a-decreasing-sequence-on-the-same-ray)

**Research proof.** Put $w=$ `10220011`, $S_c(x)=x0cc$ for $c=\pm1$
(digit 2 means $-1$), $T=S_1\circ S_1$. Choose any $m,n\ge0$ and any
string $q$ of $2n$ units. At $z=S_c(S_1(T^m(w))q)$ one has

$$
(d,e)=18^{m+1}3^n(63,72),\quad
(\alpha,\beta)=(-1,-c),\quad
J=9^{m+1}3^n,\qquad J/d=\frac1{126\cdot2^m}
$$

for the matching $\lambda=-c$. The coefficient at $8d+J$ in
$B^7-\lambda A^8$ is $c(-1)^m$. The other sign gives $J=0$ and
coefficient $c$ at $8d$. Thus adding unit pairs can increase the
absolute contact indefinitely while leaving relative contact fixed.

## Audit of the precision

Write $O(h)$ for terms of order at least $h$. A relative window $h$
after removing the monomial determines coefficients strictly below $h$.
Raising units to positive powers preserves that window by factorization.

**Start.** By [seed_data and seed_linear](../../../lean/WittCarryAtlas/Binomial/Seed.lean)
the seed is safe, ends in a unit, and has orders $(63,72)$ and signs
$(-1,-1)$. Its normalized units satisfy $U_1=1,V_1=0$, so
$V^7-U^8$ starts with $+t$. The
[family_plus theorem](../../../lean/WittCarryAtlas/Binomial/Families.lean)
gives safety, a unit ending, the same signs, orders $(63R,72R)$ and
normalized order $j=9^m$ at $T^m(w)$, where $R=18^m$.
Keep its normalized leading coefficient $L$ for now.

**Enter slope $7/4$.** For any safe unit ending with $d<e<2d$,
[Band.block_data and Band.block_windows](../../../lean/WittCarryAtlas/Binomial/Block.lean)
give the same hypotheses after $S_i$, orders $(3e,6d)$ and signs
$(\beta,-i)$. The new units are $V^3+O(h_A), U^6+O(h_B)$ with

$$
h_A=\min(\lceil 3e/2\rceil,4d-2e),\qquad
h_B=\min(3(e-d),2d).
$$

For $S_1$ at the start these windows are $108R,27R$. The new orders
are $(216R,378R)$ and both signs are negative. With primes denoting
the new units,

$$
(V')^4-(U')^7=U^{24}-V^{21}+O(27R)
=-(V^7-U^8)^3+O(27R).
$$

Since $3j<27R$ even for $m=0$, the new order is $3j$ with coefficient
$-L$ over $\mathbb F_3$.

**Each inserted pair.** Now write the current orders as $D,E=7D/4$
and the normalized order as $h$. The exact first update is
$A'=B-iA^2$ by [UnitResponse](../../../lean/WittCarryAtlas/Ternary/UnitResponse.lean).
Use [Safe.unit_cube](../../../lean/WittCarryAtlas/Ternary/FourBranches.lean)
for $B'=A^3+O(4D)$. Its cutoff $N$ requires $N\le4D$,
$2N\le3P+1$, $N\le3E$, with
[$P=\min(3D,2E)$](../../../lean/WittCarryAtlas/Ternary/DivisibilityScales.lean).
Here $P=3D$. The intermediate orders are $(E,3D)$, with safety
preserved by Safe.unit and a unit ending. At this step $P'=3E$ and
$N=6D$ works since $6D\le4E$, $12D\le9E+1$ and $6D\le9D$.
For any second unit $k$,

$$
A''=B'-k(A')^2=A^3+O(2E),\qquad
B''=(A')^3+O(6D)=B^3+O(6D).
$$

The result is again safe and unit-ending. Both orders triple and the
signs persist. Relative errors start at $2E-3D=D/2$ and
$6D-3E=3D/4$. Thus the normalized difference agrees with the cube
of the old one below $D/2$. Initially $3h=9j<108R=D/2$.
Tripling both $h,D$ preserves this strict inequality and cubing
preserves the coefficient. After $n$ pairs,
$D=216R3^n$, $h=3j3^n$ and the coefficient is $-L$. This includes
$q$ empty.

**Return.** At $S_c$ the block windows are $D/2,2D$.
The resulting normalized difference is

$$
U^{42}-V^{24}+O(D/2)
=-(V^4-U^7)^3(V^4+U^7)^3+O(D/2).
$$

The second cube has constant $2=-1$. Since $3h<D/2$, the order
is $3h$ and the coefficient stays $-L$. Taking $n=0,c=1$ proves
inductively that the coefficient at $T^m(w)$ is $L=(-1)^m$.
Restoring $\beta^7=-c$ gives the signed coefficient stated above.
For the opposite sign the uncancelled coefficient is $-2c=c$.

This confirms the family in §3 independently of its general isolation
argument. The $n=0$ orders and signs already follow from family_plus
and family_minus. The extension and the coefficient calculation here
are paper arguments using the cited Lean statements.

## Finite replay

The 22 rows were frozen at `f1770be` before computing them. Rebuild
from the repository root with Python 3.9+ and GMP (omit the two
Homebrew flags when GMP is already on the compiler search path).

~~~sh
c++ -O3 -std=c++17 exploration/fast_suffix.cpp -I/opt/homebrew/opt/gmp/include -L/opt/homebrew/opt/gmp/lib -lgmp -o /tmp/witt-18-vela-ghost
python3 -B research/chapter18/returns/check.py /tmp/witt-18-vela-ghost | diff -u research/chapter18/returns/predicted.csv -
~~~

The diff was empty. [check.py](check.py) takes the two rows $A,B$
from the same [integer ghost driver](../../../exploration/fast_suffix.cpp)
as the earlier study. It discards surplus $A$ coefficients, normalizes
both rows, then multiplies truncated polynomials without series division.
The CSV lists inclusive input cutoffs. These keep normalized degrees
through 1, 9 and 27 respectively for the seed, the two plain returns
and the eight one-pair returns. A zero comparison through the cutoff
would give only a lower bound and stops the script. Shared ghost
arithmetic limits the independence of this check.

The guess that multiplying the absolute excess always improves $J/d$
fails already on the first return. No member here beats the seed.
For cycle 2 test $63J\le d$ separately on both signs, starting with
double-zero entrances at scales divisible by three, outside the earlier
restricted bound. These returns alone give no universal bound.
