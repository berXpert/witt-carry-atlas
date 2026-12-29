# RR17 · Cubic moments on a ternary line

Base `584f7419e95935c8ea97d8a0756a4c6651a942cf`,
[forecast](../forecast.md) `0131a65`.
The [Lean module](../../../../lean/WittCarryAtlas/RR17.lean)
uses Std. Replay from the root with the pinned toolchain.

```sh
(cd lean && lean WittCarryAtlas/RR17.lean)
```

Write $u=U_{27}$. For one scalar component of the weights on a line,
let $m=\sum w(u)u$ and $n=\sum w(u)u^2$. Extend by zero to any absent
points, including those outside the arithmetic image. The theorems in
namespace `WittCarryAtlas.RR17` assume $\sum w(u)=0$.

Theorem `cubic` evaluates the weighted sum of the product
$(a+ru)(b+su)(c+tu)$ as
$$
m(rbc+asc+abt+rst)+n(rsc+rbt+ast).
$$
The constant term drops out by zero mass. The term $rst$ enters
the first coefficient because $u^3=u$ on the ternary field.
Taking one or more factors identically one includes lower degrees.

Theorem `omitted` gives $n=-rm$ if the site at parameter $r$ has
zero weight. Theorem `recover` gives $w(u)=-(n+um)$ at every site.
The identities apply separately to each of the three components.
The [RR16 line geometry](../../rr16/README.md), the zero masses,
arithmetic membership and selection of compatible lines remain
external to these finite identities.
