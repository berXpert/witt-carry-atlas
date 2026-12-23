# A. Geometry of the response polynomials

[Roadmap](../ROADMAP.md) · [Three-point study](../../geometry/three-points.md) · [Direct measurements](../../geometry/three-points-results.txt)

The reflection $t\mapsto-1-t$ has one fixed point on the ternary line. For $z=(t-1)^2$, write $A(t)=\bar A(z)$. Then

| Point upstairs | Point downstairs | Multiplicity upstairs |
|---|---|---|
| $t=0,-1$ | $z=1$ | $o_1(\bar A)$ |
| $t=1$ | $z=0$ | $2o_0(\bar A)$ |

![Reflection quotient and sibling contacts](../../geometry/geometry.svg)

For the word 112 all three upstairs multiplicities equal six. Downstairs the two measurements are six and three. This gives a concrete control for [the missing-power question](../missing-powers/README.md).

## Two runs

For $1^a2\,1^b2$ the [reviewed odd-run argument](two-run-excess-review.md#why-every-odd-case-is-strict) gives $d_0<d_1$ whenever either length is odd. For even lengths the centered order is $4\cdot3^{(a+b)/2}$. The [reviewed equality criterion](two-run-excess-review.md#equality-criterion) gives equality for such lengths exactly when $(a+b)/2+\mathbf1_{a>0}$ is nonzero modulo three. In particular $(2,2)$ fails and $(2,4)$ succeeds.

[Astra’s independent review](astra/g4-g5/README.md) confirms both the criterion and the [first difference between placements](two-run-excess-review.md#first-difference-for-any-two-placements). The [231-pair census](astra/g4-g5/checks.md) includes 47 equalities. The general second coefficient and [inclusive endpoint correction](astra/g4-g5/endpoint.md) await separate proof review. The [40-digit coefficient check](astra/vanishing-endpoints/README.md) computes two zero trits at one endpoint (not a whole-polynomial identity), and the longer 46-digit case remains a forecast.

The [short inclusive-update reduction](vela/inclusive-update.md) isolates the older odd-row correction and the remaining G5 transport and formal precision obligations.

A translation of a truncated polynomial about zero is unreliable away from zero. Use a complete polynomial or compute fresh centered ghosts.
