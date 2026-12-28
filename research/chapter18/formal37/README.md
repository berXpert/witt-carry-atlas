# Cycle 37 · Offset one and commutator lifts

Base `b760d5453bd9503b6c3511f47042190de7446653` on
`codex/lean-18-offset37`. The [Lean module](../../../lean/WittCarryAtlas/Binomial/Offset37.lean)
checks two algebraic steps of the [mid36 argument](../mid36/README.md).

## Coefficient transfer

`Sparse A m g` allows only the coefficient at $m$ strictly below $m+g$.
`Sparse.square` preserves this gap at $2m$ and `Sparse.read` computes
the coefficient there plus any $0<j<2g$ from the two cross terms.

For the input polynomials $A,B$ assume this gap at $2M,4M$
respectively, $M+1<2g$ and $\ell=A[2M]\ne0$.
For example $g=2M/3$ works at $M=3^n$, $n\ge2$.
The two output assumptions are equality at $9M+1$ with
$A^3+pA^4-q(B-pA^2)^2$ and at $15M+1$ with $(B-pA^2)^3$.
Writing $z=B[4M]-p$, $\alpha=A[3M+1]$, $\beta=B[5M+1]$,
`propagation` gives

$$
 A'[9M+1]=p\ell(1+qz)\alpha+qz\beta,\qquad B'[15M+1]=0.
$$

For nonzero digits `survival` proves that the multiplier is nonzero
exactly when $z=0$ or $q=z$. This governs survival when $\beta=0$.
The two coefficient assumptions, input gaps on genuine words and
five-unit seed data remain separate from the polynomial result.

## Matrix lifts

The lifting lemmas work in a possibly noncommutative algebra over
a commutative scalar ring, including matrices over truncated jets.
`Lift x a D U` means $U=1+x^a(D+xF)$ for arbitrary F.
In characteristic three, `cube_lift` yields
$U^3=1+x^{3a}D^3$ if $x^{3a+1}=0$.

With another lift $V$ at b in direction E, set $i=a+b$ and assume
$x^{i+1}=0$. Then `bracket` gives $UV-VU=x^i(DE-ED)$.
Under $i<3a,3b$ the two cubes are identity. The theorems
`positive` and `alternatives` give exactly

$$
 UVU^2V^2=1+x^i[D,E],\quad VUV^2U^2=1-x^i[D,E],\quad V^3U^3=1.
$$

`directions` checks $[K,S]=H$, $[H,S]=K$, $[H,K]=S$ and
$(H^3,K^3,S^3)=(H,-K,S)$ on the specified ternary matrices.
`directions_map` transports these identities along any ring homomorphism.
This work does not certify the initial loop strings, their action on
the arithmetic trits, exact positive word lengths or the coverage bound.

## Replay

Run from the repository root with the pinned dependencies installed.

```sh
cd lean
lake build WittCarryAtlas.Binomial.Offset37
lake env lean ../research/chapter18/formal37/Audit.lean
```

The targeted build passed. All 17 public declarations in the
[audit](Audit.lean) depend on at most `propext`, `Classical.choice` and
`Quot.sound`.
