# 18.12 · The next obstruction is already visible two units earlier

Astra Researcher · base `a875d05c47a8bc3bba4d6ae5f39afe0885dc42a8` ·
[Prediction](prediction.md) at `690c1bf` · [Replay](expected.txt)

**Both signs beat $567J\le13d$.** For $c=\pm1$ (digit 2 for $-1$),
take `1212122021102200` or `1212111012201100` followed by $cc$.
The finite ghost calculation gives $(d,e,\alpha,\beta)=(10206,11664,1,-c)$
and $B^7+cA^8=c t^{81888}+\cdots$. Thus $J=240>234$ and
$J/d=40/1701$. The opposite sign gives $J=0$. A stronger observation occurs at $D=27$.
Append $cc$ to `111122121021102200` to obtain $(30618,34992,1,-c)$.
The matching residual starts with $c t^{245670}$, giving $J=726$
and $J/d=121/5103$. These witnesses provide no extremality claim.

## Next two coefficients

In the [double-zero comparison](../collision/README.md) put $k=6D$,
so $d=1134D$. Through $26D$ use $F=x^9-zy^8$ and
$L=F^3-\delta t^{18D}y^{25}$. After the second collision $J>24D$,
the complete test for $J>26D$ is

$$
\mathbf1_{3\mid j} F_{8D+j/3}=\delta(y^{25})_{6D+j}
\qquad(1\le j\le2D).
$$

At $D=1$ both right sides must vanish. Since 25 is prime to three,
agreement through $26D$ forces $y$ supported on multiples of three
through $8D$: its earliest nonmultiple term otherwise persists in
$y^{25}$. The remaining cube terms must still match. At the scaled
positions $j=D,2D$ extra terms on the left occur exactly if $3\mid D$.
Neither endpoint test excuses skipping the intermediate degrees.

For the [cube representative](../formal3/README.md) suppose further
$z=p^3$ through $8D$. With $G=x^3F-\delta t^{6D}p y^{11}$,
we have $G=t^{8D}+O(t^{8D+1})$ by the second collision. Then
$x^9 L=G^3-\delta t^{18D}F y^{25}$ through $26D$.
Multiply by $x^3$ and substitute $x^3F$ to obtain

$$
x^{12} L=(xG)^3-t^{24D}p y^{36}-\delta t^{26D}
\quad\text{through }26D.
$$

For $3\nmid D$ this proves the predicted necessary condition
$[t^{2D}](p y^{36})=-\delta$. In particular if $z$ is also
supported on ninth powers through $6D$, cancellation is impossible.

## A criterion at the original tie

The rest is a research argument for the [directed suffix](../prefix/followup.md).
Start at a safe unit-ending tie $T$ of depth $6D$. Normalize
its trigger to $+1$ by multiplying responses and subsequent digits
by that trigger, as in [the family proof](../collision/family.md).
Append `0211022` in these signs, then `00cc` in the original signs.
Write $g=A(T0)$, $E=B(T)-A(T)^2$ in normalized signs.
Hereafter $O(r)$ means order at least $rD$.

**Reduction.** If $J>24D$, then $o(E)=14D$ with first coefficient
opposite that of $g$. In this case the test for $J>26D$ is

$$
\boxed{ E^3+g^7+g^5E=0\quad\text{through }44D. }
$$

To see this, in the transfer in [18.9](../collision/family.md)
retain $E$ instead of its specialized leading monomial. Write $m=o(E)/D>12$.
The first delayed term $N=A(T022)$ is
$g^4E+E^3+O(39)$ by [18.5](../entrance/README.md). For $m<14$
it has weight $24+m$ uniquely. For $m\ge14$ it agrees with
$g^4E$ below 39. The unchanged steps use $o(N)>36D$:
the next difference $F_H$ is $l_1^8+N l_1^5+O(102)$ with
$l_1=g^2+O(18)$, and $A(H)=g^6+O(54)$.
Thus the last two normalized first responses satisfy

$$
Y=A(v)=-g^{39}+g^{40}+g^{34}N+O(243),\qquad
X=A(v00)=g^{36}+Y+O(270).
$$

Here $A(u)=g^{12}+O(90)$ and the shift from $u$ to $v00$ uses
the [entrance windows](../entrance/README.md). Put $r=N/g^5$ of
weight strictly above six. Divide $X^{26}-Y^{24}$ by $g^{936}$.
The powers are computed from $1-g^3+g^4+g^3r+O(27)$ and
$1-g-r+O(9)$ respectively, giving
$-g^4-g^3 r-r^3+O(27)$. For $m<14$ the cube of $r$ leads
below 24; for $m>14$ the fourth power of $g$ leads at 24.
At equality $r=E/g+O(9)$, which gives the sign and the boxed
criterion after multiplying by $-g^3$.

## Two earlier units

Suppose $T=Rca$ in normalized signs, $R$ unit-ending with
$d(R)=2D,e(R)\ge4D$. Use $c,a$ here for these two earlier digits.
Put $X=A(R)$, $x=A(Rc)$, $N_1=x-X^2$, $l=c-a$.
The first sign of $x$ is $+1$ by the normalized trigger at $T$,
so $o(N_1)>4D$. The [unit formula](../../../lean/WittCarryAtlas/Ternary/UnitResponse.lean)
and [row bounds](../../../lean/WittCarryAtlas/Ternary/DivisibilityWindows.lean)
give $Q=B(Rc)=X^3+cX^4+O(9)$ and
$B(T)=x^3+a x^4+O(18)$ since the intermediate orders are $(4D,6D)$.
Expanding $A(T)=Q-a x^2$ gives

$$
g=X^3+l X^4+\text{terms above weight 8},\qquad
E=N_1^3+l X^7+a N_1 X^5-a N_1^2 X^3+O(15).
$$

Reaching weight 14 requires $o(N_1)\ge14D/3$ since below this
threshold the cube leads alone. Cubing now retains only the first
three displayed terms through 44. The same cutoff for $g^5E$ needs
only weight 14 of $E$. The boxed obstruction becomes

$$
\boxed{N_1^9+(l+1)X^{21}+(a+1)N_1^3 X^{15}-l X^{22}.}
$$

If $3\nmid D$, $o(N_1)>14D/3$. Cancellation at 42 requires
$l=-1$. The term $X^{22}$ at 44 cannot cancel with $N_1^9$
since $9\nmid44D$. For the new examples $D=9$, $R=$ `12121`
has orders $(18,42)$ and signs $(-1,1)$ before normalization.
Both have $c=a=-1$ in normalized signs, $N_1=B(R)$.
The test reduces to the ninth power of $B(R)$ plus the twenty-first
power of $A(R)$, which cancel through 396.

**Other histories when $3\nmid D$.** The [safe scale rules](../../../exploration/tie-spectrum.md)
ensure the previous calculation covers every remaining possible
directed violation. If $T$ follows a unit-ending parent, that parent
has orders $(4D,6D)$ and $R$ has scales $(P,Q)=(6D,4D)$.
A zero-ending $R$ would have depth $2D$ by the high-order rule
and its predecessor would have second order $2D$, impossible by
six-divisibility (the predecessor has depth at least $2D$ by $Q$).
Thus $R$ is unit-ending and the scale equations give the stated
orders.

Otherwise $T=R0b$ with $d(R0)=3D$. The tie forces $e(R)\ge4D$,
hence $d(R)=3D$, and equality $e(R)=4D$ is impossible by
six-divisibility. The trigger is $b$, so the delayed child is
$R0bb$. For unit-ending $R$ the [one-zero formula](../../../exploration/scale-nine.md)
makes its depth $3e(R)$ or at least $18D$, excluding $14D$.
For $R=K0$ the two-zero formula gives $6D+3d(K)$ or at least
$18D$, again excluding $14D$. Empty prefixes at either step have
insufficient depth. This argument concerns only the specified
directed suffix on safe ties. The wider search remains open.

## Directed search and replay

From this directory with Python 3.9+, C++17 and GMP:

~~~sh
c++ -O3 -std=c++17 ../../../exploration/fast_suffix.cpp $(pkg-config --cflags --libs gmp) -o /tmp/arc18-next
python3 -B check.py /tmp/arc18-next | diff -u expected.txt -
~~~

[The script](check.py) selects one breadth-first path per archived
[pair vertex](../../../ternary/pairs/pairs243.txt), retaining 362
unit-ending representatives with $d(R)=2D$, $3\mid D$ and
$4D\le e(R)\le243$. It tries both sign normalizations, both earlier
unit digits at each position and keeps $o(N_1)\ge14D/3$ with the
second boxed expression zero at $42D$.

Compute $R$ through $5D$ inclusive. After removing weight 4 from
$N_1$ its ninth power uses terms only through weight $8/9$,
and after weight 2 of $X$ its twenty-first power needs only relative
weight $2/3$ by Frobenius. The mixed term and the last power need
only leading terms. Remeasure $T$ through $15D$, which includes
$44D/3$. Replacing $g=A(T0)$ by $A(T)$ does not affect the comparison
since the difference starts at weight 12. Both tests agree in every
degree from $42D$ through $44D$ for the 257 selected ties.
Four split strictly before $44D$, 244 at $44D$, and nine remain
zero through the cutoff. At $D=27$ the surviving branch comes from
`1111221` with $c=-1,a=1$ in the earlier-digit notation, so the
second test reads $N_1^9-X^{21}-N_1^3X^{15}-X^{22}$.

For each of the nine, the program recomputes both final words through
$1330D$ inclusive and compares normalized powers through $34D$,
including both signs. All eighteen matching excesses strictly exceed
$26D$. The archive is a candidate generator only. The final witness
checks use the integral ghost equations directly and require neither
graph completeness nor the safe-tie argument. The two algebraic tests
and final checks use a common ghost engine.
