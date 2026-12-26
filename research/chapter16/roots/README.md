# Must every high stem come from a cancellation?

**Yes through length twelve. The universal converse remains open.**
The [length-twelve census](../roots12/README.md) found exactly
17,126 high stems on each side and 3,660 unequal pairs under a last-sign
flip, as predicted. All 122,778 other ties were at or below threshold.
Together with [earlier lengths](../mirror7/README.md), this gives
52,496 high stems among 238,472 ties, with a unique parent for each.

Here a stem s ends in a unit and has orders $(m,2m)$. Its delayed sign
$\beta$ cancels the leading term in $A(s\beta)$. Write f and g for
the orders at $s0(-\beta)(-\beta)$ and $s0\beta\beta0$. High means
$\max(f,g)>7m$. The proposed parent is the tie u obtained by stripping
a final zero and a unit b. The cancellation is available at u.
The path to s takes zero there. It does not traverse the cancelling
child. This distinction also separates this problem from the
[three-step descent](../guard/descent.md).

Under the growth bounds the [forward implication](../exchange7/README.md)
holds, with the [signed calculation in Lean](../highlean/README.md)
conditional on the stated series inputs. For the converse before a
first exceptional zero, combine the [two-unit test](../highroot/README.md)
with the following result. All bounds here are paper arguments.

## Zero before the last unit

Let $s=u0b$, $x=d(u)$, $h=e(u)$, and let k be the order of the
delayed child of s. Among ties of this shape the only possible
additional high stems satisfy one of two exact tests.

| u | Necessary and sufficient for an extra high stem in this row |
|---|---|
| Ends in a unit, $3h=4x$ | $k=6x$ exactly |
| Ends in zero, $u=v0$ | v ends in a unit and $3d(v)=4e(v)$ |

The empty u gives no high stem. A one-digit tie has $m=2,f=g=13$.
The [order replay](check.py) counts 1,184 stems in the first boundary
through twelve, all with $3k<13x$. It finds no v on the second
boundary. In particular a first counterexample in the second row
would already need a descent with ratio exactly $4/3$.

### Proof

Use the [growth transitions and repeated-sign computation](../../../exploration/growth.md#3-which-triples-still-need-work).
For unit-ending u, $3h<4x$ precludes a tie. In the remaining cases
$m=2x$. Write $a=A(u), B=B(u), X=a+B, S=A(s)$,
$R=C(s)-S^3$, $E=A(s\beta)$ and $\alpha=[t^m]S=-b$.
As in the [boundary calculation](../highroot/README.md#reading-the-boundary),
$R$ has order at least $9m/2$, so $k<5m/2$ precludes high.
Otherwise through degree $7m$,
$$
 F=S^4E-S^2(R+S^5),\qquad G=F+S^7.
$$

We need the correction through $10x$. For unit-ending u with
$3h\ge4x$, and zero-ending u with $P(u)\ge3x$, the old row
$L_4$ vanishes through $10x$ since $9P(u)/2>10x$.
The [two scalar corrections](../transfer/README.md#second-step--preserving-the-precision)
therefore give
$$
 R\equiv bX^{10}-(a^9+520757X^9)/3
$$
through that degree, with compatible integral lifts. The common
ninth power and terms with one or two B factors disappear modulo
three after division. At $3h=4x$ exactly one more term survives,
$-520757\binom93 a^6 B^3/3\equiv a^6 B^3$.
The tie then forces $[t^h]B=b$, since the coefficient of the
second response at $4x$ is $[t^h]B+b$ and must be nonzero.
Thus $R+S^5$ vanishes through $10x$ except on that boundary,
where its coefficient is b. Consequently $k<6x$ is excluded in
these cases. Writing $c=[t^{6x}]E$ when $k\ge6x$, the two heads at
$14x$ are $(c,c-b)$ off the boundary and $(c-b,c+b)$ on it.
The latter pair has a zero exactly when $k=6x$.

For unit-ending u strictly above the boundary, $h<2x$ gives
$k=3h<6x$, and $h>2x$ gives $c=-b$, excluding both. Equality
$h=2x$ is precisely the generated case.

For zero-ending u put $J=B(u0)$. If $P(u)<3x$ then
$o(J)=P(u)$ by the zero transition and $k=2x+o(J)<5x$.
Otherwise $o(J)>3x$ gives $k=5x$, including empty u.
Equality $o(J)=3x$ requires $u=v0$ with $e(v)=x\le d(v)$
and v unit-ending. The repeated-sign formula gives $k<6x$
for $3d(v)<4x$. For $3d(v)>4x$ only $-bJ^2$ contributes at
$6x$, yielding $c=-b$. At equality the other contribution is
$X^2 A(v)^3$, so $c=[t^{d(v)}]A(v)-b$ belongs to $\{0,b\}$.
Exactly one side is high, as claimed.

[How the 122 and 211 gap travels](reversal.md) · [Output](results.txt)
· [Replay](../../../CHECKS.md#cycle-twenty-five)
