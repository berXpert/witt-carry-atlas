# Cycle 7 · Reading the oriented coordinates after a parameter change

[Lean module](../../../lean/WittCarryAtlas/Binomial/Recovery18.lean) · [Audit](Audit.lean) · [Original decoder](../clipped/windows.md) · [Research questions](../assessment.md)

Base `a4e410d9f16498f7df819639036f8dcb15ce10c4`. Lean 4.30.0.

## Which readings survive?

Over $\mathbb F_3$, let $f$ be a polynomial of order one and
$m=\operatorname{ord}B$. Read $s=[t^m]B$ and orient the two labeled
coordinates by $g=s(A+B)$ and $E=sB-A^2$. The support assumptions below
allow any coefficient listed to vanish. They impose no condition above
the cutoff for that coordinate.

| $m$ | Allowed $g$ through its cutoff | Allowed $E$ through its cutoff | Preserved readings |
|---|---|---|---|
| 108 | 54, 72, 78 through 78 | 126 through 126 | $s,g_{54},g_{72},g_{78},E_{126}$ |
| 324 | 162, 216, 234 through 234 | 378 through 378 | Four scaled coefficients and the trigger |
| 324 | 162, 216, 234, 240, 242 through 242 | 378, 396, 402, 404 through 404 | $s$ and both complete windows, including zeros |

The sign can be read **after** substitution. The proof recomputes
the orientation from $A(f),B(f)$ and shows that it equals $g(f),E(f)$.
Consequently any decoder using the preserved data receives exactly
the same input. The Lean hypotheses do not require a graph vertex.
The support census, decoder correctness and any last-digit or contact
ambiguities remain separate research questions.

## Why the gaps suffice

A target index $j$ is protected if every nonzero term of degree $i<j$
has some $3^r$ dividing $i$ but not $j$. Frobenius makes $f^i$ a
polynomial in $t^{3^r}$, so its coefficient at $j$ vanishes. Terms
above $j$ cannot contribute because $f$ has order one. This leaves

$$
[t^j]g(f)=g_j([t]f)^j .
$$

For even $j$ the factor is one. For odd $j$, substituting $-t$ reverses
the sign of a nonzero reading. To preserve a whole window through $N$,
it suffices that each allowed index $i$ be even and admit $3^r\mid i$
with $i+3^r>N$. In the longer scaled windows these first possible
corrections occur at 243 and 405 respectively.

The formal statements concern polynomials. For a formal parameter
change, truncating it at the desired cutoff gives the same readings
by finite coefficient dependence. The formal-series truncation step
is outside this Lean module.

## Two verified failures

- For $g=t^{54}+t^{70}$ and $f=t+t^3$, the coefficient at 72 changes
  from zero to one. The extra term violates the sparse support assumption.
- For $g=t^{54}$ and $f=t^3+t^5$, the original coefficient at 72
  is zero while the substituted coefficient at 216 is two.
  The substitution has order three. Tripling the index does not recover
  that reading.

These are polynomial controls. No Witt word realization is asserted.

## Replay

From `lean/` run

```sh
lake build WittCarryAtlas.Binomial.Recovery18
lake env lean ../research/chapter18/formal7/Audit.lean
```

Imports are `WittCarryAtlas.Algebra.OrderBounds`,
`Mathlib.Algebra.Polynomial.Expand` and `Mathlib.Algebra.Field.ZMod`.
Within `WittCarryAtlas.Binomial.Recovery18`, the general results are
`Protected.weight`, `Protected.read`, `leading`, `Supported.window`
and `orient`. The applications are `original`, `scaled`, `extended`,
`recover_original` and `recover`. The two examples are `intrusion`
and `ramified`. The build passed. All twelve declarations reported
`[propext, Classical.choice, Quot.sound]`.
