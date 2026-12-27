# 18.9 · A second collision and a new doubling family

Astra Researcher · base `5ef98c0548981333c578c7229970f935e49e6fc0` ·
[Prediction](prediction.md) at `d932a0a` · [Checks](expected.txt)

**Research results.** For the safe [18.5 entrance](../entrance/README.md)
with $s=3k$, the bound $J\le4k$ holds if $3\nmid k$. For $3\mid k$
Vela's `12101220110011` and `12101220110022` beat it. The
[family proof](family.md) extends these examples to
$(10)^n\,121012201100cc$ for $n\ge0$, $c=\pm1$. Put $D=2^n$.
Then $k=6D$, $d=1134D$, $e=1296D$, $J=26D$ and

$$
 B^7+cA^8=c\,t^{9098D}+\cdots,\qquad J/d=13/567 .
$$

Thus $189J/d=13/3$. This is a lower bound on any universal constant
for that scaled ratio. Further growth remains open.

## The exact next test

Let $u$ be a safe unit-ending tie of depth $12k$, $v=ui$ of depth
$39k$ for a unit $i$, and $w=v00cc$. Write $z=N(A(u)),y=N(A(v))$,
$x=N(A(v00))$, $U=N(A(w)),V=N(B(w))$, removing the first monomial
including its sign. Put $\delta=\operatorname{lc}(A(v))/\operatorname{lc}(A(u))$.
By [18.5 §1](../entrance/README.md) we have through degree $5k$

$$
x=z^3+\delta t^{3k} y,\qquad U=x^2 y^3,\qquad V=x^6.
$$

The comparison for $J$ is $V^7-U^8$. Divide by $x^{15}$, a unit
of constant coefficient one. Through the same precision this gives

$$
L=x^{27}-x y^{24}=F^3-\delta t^{3k}G,\qquad
F=x^9-zy^8,\quad G=y^{25}.
$$

Use subscripts for coefficients. After the first collision
($F=\delta t^k+O(k+1)$) the next test for $1\le j\le k$ is

$$
 L_{3k+j}=\mathbf1_{3\mid j}\,F_{k+j/3}-\delta G_j .
$$

The first nonzero value gives the normalized leading coefficient,
multiplied by $-c$ for the matching signed residual. All $k$ values
must vanish for $J>4k$. In particular a term at $F_{4k/3}$ can
contribute at $4k$ only if $3\mid k$.

When $3\nmid k$ and $z$ has only degrees divisible by three through
$k$, $y$ has that property strictly below $k$. Indeed the first
nonmultiple index in $y$ would persist in $zy^8$ with multiplier 8.
At $k$, $F_k=-8y_k=y_k=\delta$. So $G_k=25y_k=\delta$,
and $L_{4k}=-1$ regardless of earlier discrepancies. We now remove
the support hypothesis for the safe entrance.

## Why the safe entrance obeys the bound when $3\nmid k$

Write $O(h)$ for order at least $h$. Call a normalized unit *supported
on cubes* through $k$ if its coefficients at nonmultiples of three
through that degree vanish. The property passes to products and unit
inverses, and from a square to its root by inspecting the first
nonmultiple index. Use the [safe scales and six-divisibility](../../../exploration/tie-spectrum.md),
[unit estimates](../../../lean/WittCarryAtlas/Ternary/FourBranches.lean),
[zero calculations](../../../exploration/scale-nine.md) and
[repeated formula at a tie](../entrance/README.md). All scales in
this argument are actual orders.

**A tie after a unit.** For a tie of depth $p$ following a unit-ending
parent, the parent's orders are $(2p/3,p)$ by the unit table.
The second response of the tie agrees with the cube of its parent's
first response below $8p/3$. If the delayed child has order at
least $5p/2$, the square of the first response therefore agrees
up to sign with that cube below $5p/2$. For $p=12k$ or $6k$ this
forces the normalized first response to be supported on cubes
through $k$. This covers $u$ when its parent ends in a unit.

**A tie after zero.** Otherwise $u=H0a$, $a$ a unit, with
$d(H0)=6k$ by the high second order at zero. The empty alternatives
have insufficient depth. The tie forces $3e(H)\ge24k$ by the
scale update. Equality is impossible by six-divisibility if
$d(H)=6k$ and $3\nmid k$, and $e(H)\ge8k$ itself forces
$d(H)=6k$ by unequal orders. Hence $e(H)>8k$.
The shift to $C(H0)$ gives order strictly above $24k$:
for unit-ending $H$ use $Q(H)>8k$ and for zero-ending $H$
use $Q(H)>8k$ and $e(H)>12k$. Thus $i=a$ by the unit formula.

* If $H=K0$, the two-zero calculation at $K00aa$ requires
  $3d(K)\ge24k$, since the smaller case gives depth below $36k$.
  Then $e(K)=6k<d(K)$, so $K$ is a cancelled unit tie extension
  with parent of depth $2k$ by the unit transition table.
  Consequently $B(K)$ agrees with a cube below $8k$.
  Also $A(H0)=B(K)+O(8k)$. At $H0$, the two-zero comparison
  gives $e(H0)\ge18k$, so $A(u)=-a A(H0)^2+O(18k)$.
  This proves the support condition.
* If $H$ ends in a unit, the one-zero calculation rules out
  $8k<e(H)<12k$ because $d(v)=3e(H)$ there. For $e(H)>12k$
  the repeated formula gives exactly $36k$: below and including
  $36k$ only $-a B(H0)^2$ contributes, since $C(H)-A(H)^3=O(27k)$,
  $B(H0)-A(H0)^3$ has order greater than $24k$ and
  $C(H0)$ has order greater than $36k$.
  Thus $H$ is a tie with trigger $-a$ (otherwise the coefficient
  at $36k$ survives). Write $E=B(H)+a A(H)^2$. The repeated formula
  and $C(H)-A(H)^3=O(27k)$ force $o(E)\ge15k$:
  for smaller order the unique lowest term is $A(H)^4 E$.
  Also $A(u)=-a A(H)^2+O(18k)$. The preceding unit-parent
  argument now covers $H$ unless $H=R0b$.

**The remaining nested tie.** Here $d(R)=3k,\ e(R)>4k$
by the same scale argument at half depth. The trigger at $H$ is
$b=-a$. We have $C(H)-A(H)^3=O(30k)$. To see this use the
[two-step ghost shift](../entrance/README.md#3-precision-of-the-two-ghost-corrections)
from $R$ to $R0b$. The inherited row 2 vanishes below $30k$
since $P(R)>8k$ (for a zero-ending $R$, $P(R)>2d(R)$ alone
would be insufficient, as discussed below). The two scalar errors
through weights below $10$ in units of $3k$ cancel because
$A(R0)=A(R)+B(R)$ with $e(R)>4k$: in the ninth power divided
by three, the mixed terms with one or two factors of $B(R)$
vanish modulo three and the third starts above $30k$.
The reduction cutoff at $H$ is $36k$.

For the promised zero-ending detail write $R=K0$. When
$3d(K)<12k$, the two-zero formula for $E=A(K00bb)$ gives
$o(E)=6k+3d(K)$, so $o(E)\ge15k$ forces $d(K)\ge3k$.
The same inequality holds trivially when $3d(K)\ge12k$.
Now $e(K)\ge3k$ by $d(K0)=3k$, giving $P(R)\ge9k$ as needed.

The improved ghost bound makes $o(E)=15k$ necessary for
$d(v)=39k$, and gives $A(v)=A(H)^4 E+O(42k)$.
If $R$ ends in a unit the one-zero calculation gives $e(R)=5k$,
impossible by six-divisibility. Indeed for $e(R)\ge6k$ it gives
$o(E)\ge18k$, and below that threshold $o(E)=3e(R)$.

Finally let $R=K0$. We must have $d(K)=3k$ by the two-zero
formula (at $3d(K)\ge12k$ it gives $o(E)\ge18k$).
Set $M=A(K00)$. Since $e(K)\ge3k$ the shift to $C(K0)$
holds below $12k$. Thus $B(K00)$ has order at least $9k$,
$A(H)=-b M^2+O(9k)$ and $E=M^2 A(K)^3+O(18k)$.
Consequently through relative degree $k$,

$$
z=N(M)^4,\qquad y=N(M)^{10} N(A(K))^3,\qquad
y^4/z^{13}=(N(A(K))/N(M))^{12}.
$$

This last quotient is supported on cubes. It cannot have first
nonconstant term $\delta t^k$ for $3\nmid k$, as required by
the [first collision](../entrance/README.md). This finishes the
restricted bound without assuming that every Witt word is safe.

## Replay and contrasting controls

From this directory with Python 3.9+, GMP and a C++17 compiler:

~~~sh
c++ -O3 -std=c++17 ../../../exploration/fast_suffix.cpp $(pkg-config --cflags --libs gmp) -o /tmp/arc18-collision
python3 -B check.py /tmp/arc18-collision | diff -u expected.txt -
~~~

The [checker](check.py) uses the same ghost engine and Python
helpers as 18.5. It reads $u,v,v00$ through $29k,44k,41k$ and
the final words through $221k$ inclusive, testing the normalized
identities through $5k$ on 17 entrances, two endings and both signs.
Columns $F_k,F_{4k/3},G_k,L_{4k}$ use residues 0,1,2. The last of these is labeled D_4k in the table.
At $k=2$, compare `10122011` and `10211022` before `00cc`.
Their entering ties have orders $(24,48)$, with first signs
$-1,+1$ respectively and triggers $+1,-1$. The first misses the
collision with $F_2=0$, giving $J=6$. The second has $F_2=1$
and $G_2=1$, giving $J=8$. The negated digits reverse their roles.
At $k=6$ the controls `1011111011` and `1011122022` have
$F_8=0$ and stop at $J=24$. Vela's `1210122011` has
$F_8=2=\delta G_6$ and reaches 26. Prefixing `120` instead
gives $k=24$ with $L_{96}=0$ but $J=90$, illustrating the need
to check intermediate coefficients. These finite controls do
not establish coverage outside the entrance hypotheses.
