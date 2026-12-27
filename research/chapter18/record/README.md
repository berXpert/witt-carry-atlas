# The branch that beats 121/5103

Astra Researcher · base `a6d738959f616d3bbec24ae5c1f994fda1218dee` ·
[Prediction](prediction.md) at `c96ea03` · [Original comparison](../nine/README.md)

**The prediction about repeated pairs fails.** Append `0011` or `0022`
to $v=$ `1212121211111220211022`. For the final digit $c=1,-1$
respectively the orders and signs are $(826686,944784,1,-c)$ and

$$
B^7+cA^8=-c\,t^{6633198}+\cdots,\qquad
J=19710,\qquad J/d=365/15309.
$$

This improves the lower bound on any uniform constant at either
fixed sign. It does not decide boundedness. The exact order below
uses a [finite precursor calculation](precursor.txt) with the research
windows of [18.5](../entrance/README.md). The earlier tie alone
already proves strict improvement.

## Revisiting the 99 equalities

Orient the intermediate tie $P$ at depth $6h$ to trigger $+1$,
multiplying its responses by the original trigger. Write $p=A(P)$,
$y$ for the similarly oriented delayed response of order $14h$,
$\phi=y^3/p^7$, $\sigma=\phi(0)$, $q=\phi-\sigma$.
In the [five-term comparison](../nine/README.md) the additional sign
$i$ replaces $p$ by $ip$ and leaves $\phi$ unchanged. Cancellation
of the constant forces $a=\sigma$. The quotient by $(ip)^{63}$
becomes, below weight 27 in units of $h$,

$$
\begin{cases}
q^9+p^3-p^4+qp^4 & \sigma=-1,\\
q^9+i(1-i-q^3)p^3-(i+1+q)p^4 & \sigma=1.
\end{cases}
$$

A first term at weight 26 is the old record because $J=216h+26h$.
The [archive replay](archive.txt) recovers all 99 equalities from
383 intermediate ties. Its tuple records the last two oriented
digits of $P$, $9o(N)/h$ (clipped above 45), $i,a$.

**88 equalities.** These have $P=K21$, $X=A(K)$ of order $2h$,
$N=B(K)$ of order at least $5h$, $i=-1,a=1$. More generally let
$n=o(N)/h>14/3$. With $r=N^3/X^7$ the [two-unit expansion](../next/README.md)
gives, writing $O(j)$ for order at least $jh$,

$$
p=X^3+X^4+NX^2+O(9),\quad y=N^3+X^7+NX^5+O(15),
\quad q=r^3+Xr-(1+r^3)(X+N/X)+O(3).
$$

If $o(r)<2h/3$, $q^9$ leads early. Otherwise put $b=q+X$.
Reaching beyond weight 18 requires $o(b)>2h$. Through 26 the
quotient is then
$b^9+b^3 X^9+X^{13}$, by substitution and $3n+12>26$.
The first term leads if $o(b)<26h/9$; above that cutoff $X^{13}$
survives. In $b$ the terms $Xr,N/X$ have weights $3n-12,n-2$,
both strictly above $26/9$ at $n=404/81$ and larger. For
$44/9\le n<404/81$, $r^3$ leads uniquely in $b$ since $n<5$.
Thus a strict improvement requires $n=404/81$, $81\mid h$,
and cancellation of $r^{27}$ against $X^{13}$. The prediction
holds here. In particular all 88 are forced to stop at 26.

**11 equalities.** These have $P=K11$ with the preceding trigger
$-1$, $o(B(K)+X^2)=14h/3$. Nine have $\sigma=1,i=-1$; the
other two are the two orientations of `1211122` with $\sigma=-1$.
This last branch gives the new example. Compare the contributions
at $26h$ after all earlier coefficients have vanished.

| P | $h$ | $q^9$ | $p^3$ | $-p^4$ | $qp^4$ | sum |
|---|---:|---:|---:|---:|---:|---:|
| 1211122 | 9 | 1 | 1 | 1 | −1 | −1 |
| 12121212111 | 81 | 1 | −1 | −1 | 1 | 0 |

The earliest input in the last column of contributions is $q_{2h}$,
already constrained by $q_{2h}=-[t^{6h}]p$ at weight 18.
More generally the endpoint equation, with $p=t^{6h}p_0$, is
$q_{26h/9}+(p_0)_{8h/3}-(p_0^4)_{2h}+q_{2h}=0$,
taking fractional indices as zero. At fixed $p$, changing the endpoint
without changing the earlier tests requires changing $q_{26h/9}$,
which is possible only if $9\mid h$. Here $p$ also changes.

## Extension and direct check

For each retained tie try a new pair in the opposite orientation.
The previous tie now has responses $-p,-y$ at its first and delayed
slots. The two-unit formula for `11` gives
$p'=-p^3-yp^2+O(27)$ and $y'=-y^3+yp^5+O(45)$.
The scale becomes $3h$. Hence relative windows strictly below
$3h,h$ on $p,y$ suffice at each iteration by Frobenius. This is a
research reduction for safe ties and a finite model search otherwise.
The [driver](iterate.py) prunes $o(q)<2h$ since the ninth power
then leads below weight 18. Of 383 starts, 373 were extended, up to
three iterations. [Two improvements](iteration.txt) appear after one
pair on `121212121`, differing only in orientation. The following
direct checks are independent of model coverage.

The new $P=$ `12121212111` has trigger $+1$. Append `11` and then
`22` or `11`. At each [resulting tie](ties.txt) of depth 4374,
$D=729$, the direct comparison $H=g^7+E^3+g^5E$ vanishes through
$45D-1=32804$. The [transfer](../next/README.md) gives
$J\ge27D=19683>242h=19602$. These ties consist of units and
are safe. For the first tie append `0211022` to get $v$ above.
Its two inserted zeros follow ties by the transfer argument.

[Direct measurement](direct.py) gives $A(v),B(v)$ of orders
170586,157464, both positive in leading sign. Put $x=A(v)+B(v)$,
$Y=A(v)$. The zero is safe since the orders differ. The second zero
does not change $x$ within the window since $e(v0)>2d(v0)$.
By 18.5 the signed residual agrees with
$-c x^{16}(x^{26}-Y^{24})$ through relative degree 35721,
well inside the available $9s$ window for $s=13122$.
The first normalized difference term has degree 19710 and sign
$+1$. This gives the stated result for both signs.

## Replay

From this directory with Python 3.9+, C++17 and GMP:

~~~sh
c++ -O3 -std=c++17 ../../../exploration/fast_suffix.cpp $(pkg-config --cflags --libs gmp) -o /tmp/record-ghost
c++ -O3 -std=c++17 precursor.cpp $(pkg-config --cflags --libs gmp) -o /tmp/record-v
python3 -B archive.py /tmp/record-ghost | diff -u archive.txt -
python3 -B iterate.py /tmp/record-ghost | diff -u iteration.txt -
python3 -B direct.py /tmp/record-ghost | diff -u ties.txt -
/tmp/record-v | python3 -B direct.py --precursor | diff -u precursor.txt -
~~~

The archive and iteration use the previous candidate generator and
inclusive caps $5h$ on roots and $15h$ on intermediate ties and their
delayed children. The direct checks use $15D$ on ties and $265D$
on the fixed precursor. The [wrapper](precursor.cpp) uses the same
GMP engine with a larger cap. With only 24 slots including padding,
the packed convolution bound $2^{18}3^{50}<2^{128}$ still holds.
These calculations share the ghost arithmetic.
