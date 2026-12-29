# RR34 · From the carry charts to a cubic witness

Base 72eb0503e02868741f122f7cd5a2b01b8895c60c.
This finite audit uses the 56 RR5 histories and the common ternary
substitution through absolute degrees 6606 and 10980. It assumes
the raw ghost implementation and [RR29 selection](../../rr29/README.md).
The calculation below predicts the points without reading any RR33
relations or computing ranks.

## Carry parameters

Write $x=U_{-2187}, s=V_{-2187}, w=V_0, v=U_{27}, h=U_{45}$.
At every nonspecial residual site the negative coordinates, in order
from offset $-2187$ through $-27$, are $(x,0,x,0,x)$ and
$(s,-x,0,x,s)$ and $U_0=-sxw$. Here x and s are signs.
Only offsets 9, 18, 27, 36 and 45 can be nonzero above zero.
These are the [RR21 raw carry and substitution rules](../../rr21/carry/README.md)
with [RR23](../../rr23/carry/README.md) and
[RR24](../../rr24/carry/README.md) positive extensions.

* On O, $s=-x$, w is a sign, $U_9=-V_9=-x$ and $V_{27}=-x-v$.
  The other three pairs at 18, 36 and 45 sum to zero. The successive
  U pivots at 18, 27, 36 and 45 are $-x,x,-x,-x$ on the first four
  substitution parameters. All four trits are independent.
* E and M have zero pairs at 9, 18 and 36. The offset $-27$ motion
  at 27 adds $(x,s)(2\beta+\alpha^2)$, so $v$ is free and
  $D=V_{27}-sxv$ is fixed by substitution. At 45 the term from 27
  cannot contribute because its stride is at least 27. Terms from
  negative offsets and zero cannot reach 45 either. The raw entry
  at 45 has even absolute exponent, leaving its coefficient unchanged
  by orientation. On E, $s=x$, w is a sign, $D=\delta x$ with
  $\delta\in\{0,1\}$ and the raw pair is $(D,-D)$. Thus $h=D$.
  On M, $w=0$, s is unrestricted, D runs through all trits and
  the final pair is zero.

This gives 324, 24 and 36 sites respectively. Projection recovers all
nonspecial sites at 33, 36 and 42. The checker compares these predictions
as sets against the cuts from the [RR25 audit](../../rr25/review/check.py)
via [RR28](../../rr28/census.py). The special chart is excluded by
$U_{-243}=0$ and contributes no sites to the minima.

## The selected incidences

The three [RR29 layouts](../../rr29/review/shifted.txt), numbered
$i=0,1,2$ in file order, have the following common form.

* E contains all eight choices of independent signs x and w and
  $\delta=0,1$ with $v=x(\delta-i)$ and $V_{27}=x(-\delta-i)$.
* M contains the six choices $s=-x$, $V_{27}=-v$ with x a sign
  and v free.

These formulas specify **selected** sites. The raw equations alone
would allow all 60 E and M sites. On O take the full half H with
$w=\sigma x$. On the other half select $U_{18}=Jx,U_{36}=Kx$
and take six points with $h=Ax$ and two with $h=Cx,v=Bx$, $C\ne A$.
Call these eight sites T. Thus $(h-Ax)(v-Bx)=0$ on T. Each minimum
is stable under simultaneous negation. At $h=0$ there are 54 sites
from H and ten from E and M. The six or the pair can add six or two
according as A or C vanishes. When both are nonzero, $C=-A$.

## A child polynomial for the cubic

The linear forms
$$
o=-U_9,\quad W=-U_0-w,\quad
t=-o+\sigma W,\quad e=-s-x,\quad w_E=U_0-w
$$
are respectively $x1_O,w1_O,x1_T,x1_E,w1_E$ on the selection.
In fact dividing linear jet readings by x gives the basis
$$
1_H,\ 1_T,\ 1_E,\ 1_M,\ w_E/x,\ U_{18}/x,\ U_{36}/x,\ v/x,\ h/x.
$$
The chart formulas express all readings in this span, using
$V_{27}=-v-o+i e$ on the selection. Independence follows first on H
by its four free trits and then on T, E and M using both w signs on E.
This description excludes the independent homogenizer Z.

For $g=-h(w-\sigma x)$ the following identity holds site by site.
$$
xvg=-\sigma t\big(A v+B(h-Ax)\big)-(1-i)h(w_E-\sigma e).
$$
Both sides vanish on H and M. On T one has $g=-\sigma hx$ and
$hv=Axv+Bx(h-Ax)$. On E one has $hv=(1-i)hx$ since
$\delta^2=\delta$. The right side is a child quadratic, which can
be multiplied by Z for the degree-three comparison. Hence the
cubic vanishes on all three actual profiles, including 70. Deciding
whether quadratic **module relations** imply this vanishing requires
the separate minimality argument. In the zero-shift control the
second term disappears because h vanishes on E.

## Replay

With regenerated RR28 cuts, run from this directory

```sh
set -o pipefail
python3 -B check.py /tmp/wca-rr28 | diff -u expected.txt -
```
