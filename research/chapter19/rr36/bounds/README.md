# RR36 · Extending the three normalizations to grid symmetries

Base `a8d81707f22e288910940fcd01d8039140fcbb12`. Use the 56 histories
at actual 45 through degrees 6606 and 10980. We take the [RR29 minima](../../rr29/README.md),
the [RR34 chart equations](../../rr34/review/README.md) and
[RR35 module transport](../../rr35/bounds/README.md) as inputs.

**Each of the 972 selected supports admits the same site normalization
as in RR35 with a grid-preserving ambient extension.** The key is to
separate the grid sign from the sign on the selected support. They
can be changed independently, although both usually go by x.

## Coordinates adapted to the two sets

Use the ternary ring with 43 variables. Put $x=U_{-2187}$,
$s=V_{-2187}$, $w=V_0$, $v=U_{27}$, $t=U_{45}$ and
$\Delta=U_0-V_6$. The [grid equations](../../rr21/README.md)
with [the last extension](../../rr24/carry/README.md) have 26
linear generators. Three of them are
$$X=U_{-27},\qquad S=V_{-27},\qquad W=V_0.$$
They read $x,s,w$ on the selected support. Set $E=-X-S$. The
other 23 generators have the following restrictions for layout i.

| Grid linear equations | Values on the support |
|---|---|
| $U_{-729}+x,U_{-243}-x,U_{-81}$ | $X,0,0$ |
| $s-x,V_{-729},V_{-243}-x,V_{-81},V_3+x$ | $S-X,-X,-X,X,X$ |
| $U_j+V_j-b_j$ for $j=3,6,\ldots,45$ | $-X$ at 9, $X+iE$ at 27, zero otherwise |

Here $b_9=x,b_{18}=-V_6,b_{27}=-V_9-x,b_{36}=-V_{12},b_{45}=-V_{15}$
and other $b_j$ vanish. In particular $V_9=x1_O$ on the selection,
so the identity $V_{27}=-v-V_9+iE$ gives the entry at 27.
Subtract the second column from the first, calling the resulting
23 linear forms $N_i$. They vanish on both sets. Define the frame
$$
F_i=(Z, X_g=x-X, \Delta, V_6,V_9,\ldots,V_{45}, X,S,W,N_i).
$$
This is invertible. Before subtracting the displayed values, the
grid linear forms and the free coordinates recover the negative jets,
then the origin pair and $V_3$, and finally all remaining U entries
by the sum equations. Replacing x by $X_g$ and adjusting the 23 forms
are elementary basis changes.

In these coordinates the grid has $X=S=W=N_i=0$, signs
$X_g,\Delta$ and fourteen free trits in the affine chart $Z=1$.
On the selection instead $X_g=N_i=0$ and $\Delta=U_0$.
The sign $X_g$ can therefore remain fixed even when x needs to
change on equal sites.

## A simultaneous map

Write $o=V_9$ and take $u=A$ if nonzero, else $u=C$. Transform
from frame $F_i$ to frame $F_0$ by the following formulas. All
unlisted frame coordinates, including $Z,X_g,N_i$ (sent to the
corresponding $N_0$), are unchanged in value.

$$
\begin{aligned}
\Delta'&=\sigma\Delta, &W'&=\sigma W,\\
X'&=X+(u-1)E, & S'&=S+(u-1)E,\\
V'_{18}&=V_{18}+Jo, &V'_{36}&=V_{36}+Ko,\\
V'_{27}&=uV_{27}+(u-1+uB)o-2uiE, &V'_{45}&=uV_{45}.
\end{aligned}
$$

The inverse uses the same coordinate formulas with parameters
$(\sigma,-J,-K,-uB,-i,u)$ instead of $(\sigma,J,K,B,i,u)$
and reversed frames, since $E'=uE$, $o'=o$ and $u^2=1$.

On the grid this map preserves the linear equations, fixes the
first sign and scales the second by a sign. Modulo the linear
equations the free trits undergo an invertible linear change.
Thus each sign square minus $Z^2$ is preserved modulo the linear
ideal. For a linear combination y of the trits the cubic
$y^3-yZ^2$ is the same combination of their cubics over the ternary
field. This proves preservation of the full homogeneous ideal in
both directions, including the field equations.

On the selection $V_{18},V_{36},V_{45}$ are the negatives of their
paired U entries. From $V'_{27}=-v'-o$ we get
$v'=u(v-Bo+iE)$. Since $V_6=0$, the formula for $\Delta'$ scales
$U_0$ by $\sigma$. Together these are exactly the [RR35 site map](../../rr35/bounds/README.md).
In particular the normalized slopes are $(1,-1),(1,0),(0,1)$ for
64, 66 and 70. The six generator readings have the same invertible
pullback as before, so the graded equivalence follows in all degrees.

## Replay

The [checker](check.py) tests the three frames, checks the adjusted
equations against RR28 restrictions, and verifies the inverse,
preservation of the grid span and sign coordinates on all basis
vectors. It checks target site and generator agreement on every
minimum. The ideal argument above uses the grid parametrization
and does not need a pointwise grid census.

~~~sh
set -o pipefail
python3 -B check.py /tmp/wca-rr28 | diff -u expected.txt -
~~~
