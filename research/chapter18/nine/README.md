# Nine ties · Why one survives longer

Astra Researcher · base `ae86302543d980a95cfce6f4533d59d9aa9d82b0` ·
[Prediction](prediction.md) at `fd29afe` · [Replay](replay.txt)

The extra term anticipated in the prediction is present. It **reinforces**
the previous four terms at eight ties and cancels them at `111122121`.
A directed extension produced 99 comparisons equaling the current record
and none higher. The expansions below are research arguments under
the [18.12 hypotheses](../next/README.md). The search is finite.

## The term below weight 45

Write $O(r)$ for terms of order at least $rD$. Normalize signs so the
trigger at the safe unit-ending tie $T=Rca$ is positive. Here $R$
ends in a unit, $d(R)=2D$, $e(R)\ge4D$, $X=A(R)$,
$N=A(Rc)-X^2$, $l=c-a$, $o(N)\ge14D/3$. At $T$ write
$g=A(T0)$, $E=B(T)-A(T)^2$. With $o(E)=14D$ the
[transfer](../next/README.md#a-criterion-at-the-original-tie) gives the
normalized comparison up to units of constant one as
$-H/g^3+O(27)$, where $H=E^3+g^7+g^5 E$. Thus a first term of
$H$ strictly below $45D$ gives $J=o(H)-18D$. Silence gives only
$J\ge27D$.

Use the same unit expansion one term further. Since $A(Rc)=X^2+N$,
$B(Rc)=X^3+cX^4+O(9)$ and $B(T)=O(12)$,

$$
g=X^3+lX^4+aNX^2+O(9),\qquad
E=N^3+lX^7+aNX^5+O(15).
$$

The discarded $N^2 X^3$ has weight at least $28/3+6=46/3$.
Below 45, the cube contributes three terms. The seventh power
contributes $X^{21}+lX^{22}+aNX^{20}$ since two corrections
cost at least four above 42. In $g^5 E$ even one correction to
the $g$ factors starts at 46. Therefore

$$
H=N^9+(l+1)X^{21}+(a+1)N^3 X^{15}-lX^{22}
\boxed{\ -aNX^{20}\ }+O(45).
$$

The boxed term starts at or after $134D/3$. It receives equal
contributions from $g^7$ and $g^5 E$, using $2a=-a$.
All [nine ties](../next/expected.txt) have $D=9h$, $c=-1$,
$o(N)=42h$. For eight of them $a=-1$, $l=0$. At degree $402h$
the old sum $N^9+X^{21}$ has the same nonzero coefficient as
$NX^{20}$. All earlier terms cancel. This gives $J=240h$.

For `111122121`, $h=3$, $a=1$, $l=1$. The first four terms
give $-1$ at $402h=1206$, the fifth gives $+1$. All coefficients
through 1211 vanish. The first term of $H$ is $-t^{1212}$, so
$J=1212-486=726$. This is $242D/9$, with $J/d=121/5103$.
All nine normalized leading coefficients are $-1$. Multiplying
by the final leading sign $\beta$ recovers the matching signed
coefficient from the [direct word calculations](../next/expected.txt).

## A second explanation from the preceding tie

All nine words have $R=Pij$ in normalized signs with $P$ a safe
unit-ending tie at depth $6h$, $S=Pi$ its delayed child at $14h$,
and $j$ any unit. Write $p=A(P), y=A(S)$ and $\phi=y^3/p^7$.
In this section $O_h(r)$ uses units of $h$. The unit formulas and
[five windows](../../../lean/WittCarryAtlas/Ternary/DivisibilityWindows.lean)
at $P$ and $S$ give

$$
X=p^3+i p^4+O_h(27),\qquad N=B(R)=y^3+O_h(54).
$$

Indeed $B(S)$ has the displayed two terms of $X$, $y^2$ starts
at 28, and at $S$ the scale for row zero is $\min(42,36)=36$
in these units. Consequently $X$ and $N$ have relative precision
9 and 12 respectively. These suffice even for $X^{21}$ by cubing.
The digit $j$ disappears at this precision.

Divide the five terms by $p^{63}$ and use
$(1+ip)^{21}=1+i p^3+O_h(27)$. For the term with exponent 22
retain $1+ip$ and for exponents 15 and 20 retain 1. This gives

$$
\frac{H}{p^{63}}=\phi^9+(l+1)
+((l+1)i+(a+1)\phi^3-l)p^3-(li+a\phi)p^4+O_h(27).
$$

In the exceptional case $i=-1,a=1$, put $q=\phi-1$. The test is
$q^9-(1+q^3)p^3-q p^4$. From $P=$ `11112` and $S=$ `111122`
we obtain $p=-t^{18}+t^{26}+O(t^{27})$ and
$y=-t^{42}+t^{44}+O(t^{45})$, hence
$q=-t^6+t^8+O(t^9)$. Through 80 the four summands are

| Summand | Surviving terms |
|---|---|
| $q^9$ | $-t^{54}+t^{72}$ |
| $-p^3$ | $t^{54}-t^{78}$ |
| $-q^3 p^3$ | $-t^{72}+t^{78}$ |
| $-q p^4$ | $t^{78}$ |

Thus the surviving term comes from $-q p^4$. Multiplying by
$p^{63}$ yields exactly the recorded sign and degree. An improvement
in this branch requires all terms of the four-summand expression
to cancel through $26h$, including any intermediate terms.

## Replay and extension

From this directory with Python 3.9+, C++17 and GMP:

~~~sh
c++ -O3 -std=c++17 ../../../exploration/fast_suffix.cpp $(pkg-config --cflags --libs gmp) -o /tmp/arc18-nine
python3 -B check.py /tmp/arc18-nine | diff -u replay.txt -
~~~

The [script](check.py) compares the three expressions for $H$ over
the entire interval $[378h,405h)$ using the same ghost engine as
18.12. Inclusive caps are $15h$ at $P,S$, $45h$ at $R$, and
$135h$ at $T$. The output coefficient columns use residues modulo
three at relative degree $24h$. The last column uses signed notation.

To generate more $P$, use the same 362 archived representatives as
[18.12](../next/check.py), now at depth $2h$ with $3\mid h$.
Read them through $5h$, try both orientations and both unit digits
at each of two positions. Keep the preceding $N$ of order at least
$14h/3$ with a nonzero delayed term at $14h$, using the expansion
for $E$ above at scale $h$. Remeasure the resulting 383 distinct
$P$ and their delayed children through $15h$, checking orders and
signs. For each use both orientations and $a=\pm1$, with $c=-1$.
Compare the five terms and the quotient on every coefficient in
the same interval. Among 1,532 predictions, 969 fall below $240h$,
464 give $240h$, and 99 give $242h$. This is a restricted search
with shared arithmetic. It makes no claim of covering all ties or
proving the general bound. Only the original nine were also tested
on their full continuations in 18.12.
