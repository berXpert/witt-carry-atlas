# RR34 · A quadratic certificate on the optional sites

Base `72eb0503e02868741f122f7cd5a2b01b8895c60c`. This argument uses
the [RR21](../../rr21/carry/README.md) and [RR24](../../rr24/carry/README.md)
carry charts of the 56 histories through 6606 and 10980, the
[RR29](../../rr29/README.md) support lists and the
[RR32](../../rr32/README.md) local readings. It does not use RR33 ranks.

## Splitting the shift

Write $x=U_{-2187},s=V_{-2187},X=U_0,w=V_0,v=U_{27},t=U_{45}=-a$.
On O the aligned carry gives $s=-x,X=w,U_9=-x$. On E it gives
$s=x,X=-w,U_9=0$. On M all of $X,w,U_9,t$ vanish. Thus for compulsory
sign $\sigma=xw$ the linear forms

$$D=w-\sigma x,\qquad d=\sigma U_9-X-w,\qquad r=D-d$$

split the reading. On O we have $d=D$ (since $-2=1$) and $r=0$.
On E and M we have $d=0$. Hence d is supported just on the optional
O sites, where $d=\sigma x$. There the six sites satisfy $t=Ax$
and the extra pair satisfies $t=Cx,v=Bx$, with $C\ne A$.

On E the raw shift is $t=V_{27}-v\in\{0,x\}$. On its nonzero part
the [three small choices](../../rr29/review/shifted.txt) have $v=kx$
with $k=1,0,-1$ respectively. This is the only small-choice parameter
needed. Use $g=-tD,h=-t(s+x),i=t^2D,j=t^2(s+x)$ in degree one.

## The cubic always vanishes

As readings on the entire support,

$$xvg=-Avd-B(t-Ax)d-ktr.$$

Indeed on the six sites $xt=A$, on the pair $v=Bx$, and on shifted E
we have $xv=k$. All other sites give zero. The right side is an
ordinary child quadratic, so the class vanishes in degree three
after homogenizing with Z. This calculation alone does not establish
generation by degree-two relations.

## Exactly one nonzero slope

For 66 parents $C=0$, and for 70 parents $A=0$. Let $\lambda=A+C$,
the unique nonzero slope. The following degree-two relations suffice.

$$
xg+\lambda Zi+(1-\lambda)Dh=0,\quad
vi=0,\quad vh=kxh,\quad xh=-Zj,\quad Dj=0.
$$

For the first, on optional O use $xt=\lambda t^2$, and on shifted E
use $xg=-D$, $i=Dh=D$. The h identities hold pointwise since h
is supported on shifted E. The two other zero classes are represented
by explicit ordinary quadratics

$$
Dj=-t(X-w+\sigma(s+x)),\qquad vi=dL+ktr,
$$

where $L=v-Bx+BAt$ at 66, $L=BCt$ at 70, and $L=v$ at 64.
On the six sites and the pair these choices give $L=t^2v$.
On shifted E we have $ktr=t^2vD$. Now multiply the first relation
by v and commute variables. The term $vDh=kDxh=-kZDj$ vanishes
and $Zvi=0$. This proves generation of $xvg$ by quadratics.

## Two nonzero slopes

At 64 parents $C=-A\ne0$. The first relation fails for **every**
scalar $\lambda$, even modulo ordinary quadratics. Its left side
is odd under simultaneous negation, and the support is antipodal.
Taking the odd part of any representing quadratic would give a linear
form. Such a form vanishes on the compulsory half, where t varies
freely with $V_{45}=-t$, so its effective t coefficient must vanish.
But the optional pair has matching parents among the six. Their two
values $(-A+\lambda)d$ and $(A+\lambda)d$ differ, a contradiction.
This excludes the displayed chain. Proving independence against
*all* quadratic relations needs the separate dual argument.

In the 45 control there is no extra pair, and E has $t=0$.
Directly $xg=-Ad$ is ordinary, so $xvg$ follows already from $xg=0$
whenever g is used.

## Replay

The pointwise [checker](check.py) tests these identities and the slope
alternatives over all 972 actual and 1,134 control minima.

```sh
set -o pipefail
python3 -B check.py /tmp/wca-rr28 | diff -u expected.txt -
```
