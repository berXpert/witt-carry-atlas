# The shared polynomial and signed gaps in Lean

Base `5729b70248c4d470b10b837ca3eef96d3420d136`. This formalizes
the final stage of the [triplet argument](../triplet/README.md).

[Head.lean](../../../lean/WittCarryAtlas/Shared16/Head.lean) works over
ternary polynomials. Write $J=X+T^5$. Then

$$
M=X^3+T^{10}X-T^{15}=J((T^5)^2+J^2).
$$

If $T,J$ have orders $D,5D+j$, then `M_order` gives order $15D+j$
for every natural $j$. When $j=0$ each leading square contributes
one in the ternary field. The factorization thus covers the boundary
case without an extra noncancellation hypothesis.

[Word.lean](../../../lean/WittCarryAtlas/Shared16/Word.lean) uses
$T=A(v)$ and $X=A(vaa)$. The `Seed` hypotheses are the orders above,
a sign $a$, $3j<2D$ and order at least $3D$ for $B(v)$.
The exact repeat formula gives agreement of $X$ below $6D$ across
both signs, so `Seed.flip` transports the same excess to either sign.

The remaining inputs in `Expansions` concern the endpoints
$S=v(a,-a,-a,0,a)$ and $L=v(a,a,s,-a,-a)$. For each chosen suffix
one assumes orders $12D,18D$ for $A(S),A(L)$ and the congruences

$$
A(Sa)=T^{24}X^3+T^{34}X-T^{39}+O(t^{40D}),\qquad
A(La)=X^9+T^{30}X^3-T^{45}+O(t^{47D}).
$$

Here $t$ denotes the polynomial variable. Deriving these four inputs
from earlier ghost bounds remains open in this formalization. The
conclusions apply whenever the inputs hold, with no additional
restriction on $s$.

* `delays` proves orders $39D+j,45D+3j$ by identifying the displayed
  main terms as $T^{24}M$ and $M^3$.
* `ties` proves orders $24D,36D$ for both the respective endpoint B
  polynomials and the children obtained by appending $-a$.
* `triple` assumes both sets of inputs on the digitwise negative with
  the same $D$ and excess $k$. Subtracting original order from mirrored
  order in the integers gives short gap $k-j$ and long gap three times
  the short gap. This also covers negative and zero gaps.

Compile both modules with the pinned Lean toolchain in dependency order.
