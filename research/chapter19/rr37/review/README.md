# RR37 · Independent module check for the slope reversal

Base 5f5272671e145471465749373d6f5ab81301afa7. Use the [RR29](../../rr29/README.md)
minima for the same 56 histories at actual 45 through 6606 and 10980.
In both cases take $\sigma=1$ and $J=K=B=i=0$. The two changes checked
here are from $(A,C)=(-1,0)$ to $(1,0)$ and from $(0,-1)$ to $(0,1)$,
respectively 66 and 70 parents at zero.

## The substitution and the generator map

Put $x=U_{-2187},s=V_{-2187},w=V_0,t=U_{45},v=U_{27}$ and
$X=U_{-27},S=V_{-27},E=-X-S$. Fix Z. Add E to
$x,U_{-243},X,s,V_{-81},S,v$, subtract E from $V_{-729},V_{27}$,
add X to t, and subtract X from $V_{45}$. Leave all other variables
unchanged. This substitution L fixes the grid pointwise because
[its equations](../../rr36/review/README.md) include $X=S=0$.
The pair $(X,S)$ goes to $(-S,-X)$ and the other coordinates change
only by multiples of X and S, proving invertibility.

In the source and target use [degree-one bases](../../rr35/review/README.md)
$$
(a,b,c,d,e,f)=(tx,tw,ts,t^2x,t^2w,t^2s).
$$
Send these six source generators, in order, to the following target
combinations
$$
(c,-b,a,d-f,d+e,d).
$$
On all higher products the rule is $p m\mapsto L(p)T(m)$ with T the
displayed generator map. The change of variables is the inverse of the
one with $t\mapsto t+S$ and the corresponding $V_{45}$ adjustment.
The generator map is only determined up to multiplication by a nonzero
scalar for purposes of this check.

**The substitution alone does not identify these two supports.**
Evaluating source coordinates after the substitution at the 184 target
points gives 12 images outside the source at 66 and 16 at 70. A trial
based solely on equality of the selected point sets would miss this
certificate. In exploratory calculations, comparing multiplication
ranks over cosets of grid linears did not yield a separation. The
candidate came from matching ranks on the variables $Z,x,s,w,U_0,U_9,t$
and solving linear equations for maps of the six generators compatible
with degree-two relations. The verification below only needs the
displayed map.

## Verification on readings

The [checker](check.py) uses the regenerated cut directly, independently
of the RR33 tables. At each degree d take the direct sum of the source
and target function spaces modulo the respective ordinary readings
$C_d$. In degree one start with the six generator pairs. At each later
degree take every pair $(m,n)$ in the preceding paired basis and all
43 variables y, and form $(ym,L(y)n)$.

The span of these pairs projects onto each module piece by [RR32
generation](../../rr32/README.md) and invertibility. The checker computes
the joint dimension and each projection dimension by adjoining the
readings to the ordinary spaces. All three dimensions agree in every
degree tested. Thus each projection is bijective, making the joint
space the graph of an isomorphism. Because every variable product
occurs, these isomorphisms intertwine all actions with the same L.
Degree nine is zero, so generation settles all higher degrees.

| Parents | Dimensions in degrees 1 through 9 |
|---|---|
| 66 | 6, 11, 16, 20, 19, 12, 5, 1, 0 |
| 70 | 6, 10, 15, 20, 19, 12, 5, 1, 0 |

From this directory, with regenerated RR28 cuts, run

~~~sh
set -o pipefail
python3 -B check.py /tmp/wca-rr28 | diff -u expected.txt -
~~~
