# Cycle 39 · Rotating complementary products

Base `b07326cf07698c62ecdac07ba757fba690ab5d31` on
`codex/lean-18-rotate39`. The [Lean module](../../../lean/WittCarryAtlas/Binomial/Rotate39.lean)
checks the algebra of the [rotating families](../mid38/README.md#moving-several-digits-together).
The characteristic-three algebra can be noncommutative. Its slot variable
$x$ is a central scalar. For statements at inclusive precision n assume
$x^{n+1}=0$, as in matrices over ternary jets modulo $x^{n+1}$.
Write $O(d)$ for multiples of $x^d$. The [Swap38](../formal38/README.md)
predicate `At x q F Z` records $Z=x^q(F+xG)$ with unrestricted G.

## Positive inverse

`Near.frob` takes $A=1+O(d)$ to $A^{3^j}=1+O(d3^j)$.
If $d3^j>n$, `positive_inverse` proves that $3^j-1$ copies of A give
both a left and a right inverse through n. For a product, invert the
factors in reverse order. This congruence applies only at the given
precision. The arithmetic trits require separate preservation by the
actual factors.

## Initial rotation

`Pair x u A B` records $A,B=1+O(u)$ and $AB=1+O(3u)$.
Take $U=1+x^u D+O(u+1)$ and $V^m=1+O(3u)$. For every
$0\le h\le m$, `rotate` proves this invariant for
$A_h=V^hUV^{m-h}$ and $B_h=V^hU^2V^{m-h}$.

For $V=1+xS+O(2)$ and $s=3^j c$, `digit_lift` gives
$V^s=1+x^b F+O(b+1)$ with $b=3^j$, $F=cS^b$.
For $h+s\le m$ and $n<b+3u$, `rotation_change` gives
$A_{h+s}-A_h=x^{u+b}[F,D]+O(u+b+1)$ and equal complementary
products through n. Compare the smaller rotation index first.
A zero direction is allowed. A first *nonzero* change requires
a nonvanishing bracket and a slot within the precision.

## Insertion

Assume both pairs satisfy the invariant at u, with $A'B'=AB$
through n and $A'-A=x^q F+O(q+1)$. Let $0<t<u$, $n<q+3t$ and
$W=1+x^t D+O(t+1)$. The theorem `insertion` proves that replacing
both pairs by $(AWB,AW^2B)$ and its primed counterpart gives

* the invariant at t for both pairs,
* equal complementary products through n,
* $A'WB'-AWB=x^{q+t}[F,D]+O(q+t+1)$.

The proof obtains the opposite change in B and equality of the
reversed products before expanding the two new products.
The cutoff $n<q+3t$ kills all terms involving the change times an
$O(3t)$ factor.

## Word assumptions and replay

Supply positive returning words for the indicated lifts, with their
sparse matrices in application order, preserving the chosen midpoint
and both offset readings. At the start use the degree-one S loop and
the degree-u H or K loop. At insertion supply the degree-t S loop.
The module leaves these digit certificates, actual word costs, slot
covering, and full realization to the research argument.

Run from the repository root with the pinned dependencies installed.

```sh
cd lean
lake build WittCarryAtlas.Binomial.Rotate39
lake env lean ../research/chapter18/formal39/Audit.lean
```

The targeted build passed. The [audit](Audit.lean) printed dependencies
within `propext`, `Classical.choice` and `Quot.sound` for 23 declarations.
