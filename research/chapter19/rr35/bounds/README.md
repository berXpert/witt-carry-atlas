# RR35 · A linear map of the actual supports

Base aa4e54ddb8c085d00ba480fd78ec25f694aa4f33. Work over
$\mathbf F_3$ at actual offset 45 through degrees 6606 and 10980
on the same 56 histories. Use the [RR29 minima](../../rr29/README.md),
[RR34 charts](../../rr34/review/README.md) and
[RR32 generation](../../rr32/README.md).

**One representative suffices within each profile.** Normalize the
compulsory sign to one and set $J,K,B,i$ to zero. Here i is the
zero-based small layout. The target slopes $(A',C')$ are $(1,-1)$,
$(1,0)$ and $(0,1)$ for 64, 66 and 70 parents respectively.

## The support transformation

Use $x=U_{-2187},s=V_{-2187},w=V_0,v=U_{27},t=U_{45}$.
On these supports $o=-U_9=x1_O$ and $E=-s-x=x1_{\rm equal}$.
Take $u=A$ if A is nonzero, otherwise $u=C$. Put $d=(u-1)E$.
From source to representative use the following linear map L.

$$
\begin{aligned}
 x'&=x+d,&s'&=s+d,&w'&=\sigma w,&U'_0&=\sigma U_0,\\
 U'_{18}&=U_{18}-Jo,&U'_{36}&=U_{36}-Ko,
 &v'&=u(v-Bo+iE),& t'&=ut.
\end{aligned}
$$

On O we have $o=x,E=0$. The compulsory half retains its four
independent trits and now has $w'=x'$. On the other half the
two old fixed trits become zero and the extra pair has $v'=0$.
The slopes go to $(uA,uC)$. On the equal chart $o=0,E=x$,
$t=\delta x,v=(\delta-i)x$ for $\delta=0,1$. Multiplying t by u
alone could lose the shifted incidence. Changing x and s there
by the same factor gives $x'=s'=ux$ and $v'=t'=\delta x'$.
On the selected mixed chart $o=E=t=w=0$ and v is free.

## Extension off the support

Fix Z. In addition to the formulas above add d to
$U_{-243},U_{-27},V_{-81},V_{-27}$ and subtract d from $V_{-729}$.
Keep each sum $U_j+V_j$ fixed for $j=18,36,45$. Use
$$
V'_{27}+v'+o=u(V_{27}+v+o-iE).
$$
The right side vanishes on the source by the chart equations.
Leave all unspecified variables fixed. Thus no variable needs to be
discarded even when its readings vanish. The inverse is the same
formula replacing
$(\sigma,J,K,B,i,u)$ by $(\sigma,-J,-K,-uB,-i,u)$.
Indeed $o'=o,E'=uE,u^2=1$, and the changes of the remaining
coordinates then cancel. This gives an invertible linear change on
all 43 variables.

## Why the modules agree

Pull back readings by L from the representative. With
$D=w-\sigma x$ one has
$$
(t')^j(x',E',w'-x')\circ L
  =u^j t^j\big(x+(u-1)E,\ uE,\ \sigma D-(u-1)E\big),
\qquad j=1,2.
$$
Here the primed symbols on the left denote the target coordinate
functions. The two blocks are invertible since u and $\sigma$ are
units. These six readings are the RR34 degree-one generators up
to order. The map of sites preserves pointwise multiplication.
Pullback takes all ordinary homogeneous child readings onto the
corresponding source readings in every degree, by invertibility of
L. Consequently it descends to readings modulo ordinary ones and
intertwines multiplication by each variable with multiplication by
its pullback. By degree-one generation it identifies the entire
cokernel submodules in those quotients. No preservation of the
original grid outside the support is required for this equivalence.

The [checker](check.py) tests inverse compositions on all ambient
axes, generator invertibility, and exact equality of the transformed
184 sites with the target for each of the 972 distinct supports.
It also checks generator values at every site. The [counts](expected.txt)
use the RR33 catalog for the original fixed-coordinate classes.
The Hilbert series separates 70 from 64 and 66, and the
[RR34 minimal cubic](../../rr34/README.md) separates the latter two.
Both invariants survive invertible graded substitutions.

From this directory with regenerated RR28 cuts, run

~~~sh
set -o pipefail
python3 -B check.py /tmp/wca-rr28 | diff -u expected.txt -
~~~
