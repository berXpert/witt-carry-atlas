# Cycle 9 · What one child reveals about its parent

[Lean module](../../../lean/WittCarryAtlas/Binomial/Child18.lean) · [Audit](Audit.lean) · [Parent law](../formal8/README.md) · [Third-scale questions](../tripling/README.md)

Base `45377255f85c452803039c3a5f87e2ad00fbd7cc`. Lean 4.30.0.

## Child-only reconstruction

Take an actual safe, unit-ending ternary Witt parent of orders
$(36k,54k)$ and append any nonzero digit $b$. Use $A,B$ for parent
responses. Read only the labeled child responses in a local parameter
changed by a polynomial $f$ of order one. From those changed responses
$a,d$ take

$$
s=d_{108k},\qquad g=s(a+d),\qquad E=sd-a^2.
$$

Let $C_3$ retain coefficients at indices $3i$ and move each to $i$.
The first parent response in this same parameter is determined by

$$
\widehat A=s C_3(E+g^2)\equiv A(f)\pmod{t^{48k}}.
$$

Indeed the [parent discrepancy law](../formal8/README.md) implies
$E+g^2=sA(f)^3$ below $144k$. Frobenius triples the indices without
changing their coefficients. The trigger survives by evenness.
This is equivariance. The recovered polynomial changes with the
parameter, with no need to know or invert the parameter change.

For a requested length $n\le48k$, it suffices to supply $E$ through
degree $3(n-1)$ and $g$ through degree $m-1$ where
$m\ge54k$ and $m+54k\ge3n-2$. These are sufficient windows.
At $k=9$ the theorem gives the following inclusive degrees.

| Parent $A(f)$ through | $g$ through | $E$ through |
|---:|---:|---:|
| 404 | 728 | 1212 |
| 414 | 756 | 1242 |
| 431 | 807 | 1293 |

The first row has two degrees of slack in $g$. The second does not
decide what a smaller $g$ window could recover using further structure.

## What remains of the second response?

For either candidate digit $c$, form $\widehat B_c=sg+c\widehat A^2$.
For the actual digit $b$, this agrees with $B(f)$ below $84k$.
The difference $\widehat B_c-\widehat B_b$ for $c\ne b$ has first
term $(c-b)t^{72k}$. Thus the candidates agree below $72k$ and
separate at that degree. This is an algebraic distinction. No claim
is made that both candidates arise from admissible parent words.

## Support under a unit step

Suppose $3^j\le L$ and the first response below $L$ has possible
exponents only at $L-3^r$ for $0\le r\le j$. Squaring carries this
support to the same offsets below $2L-3^j$. The first slot is the
square of the old first slot. Every later slot is minus the product
of the first and corresponding old slot. This follows from the gap
between $L-3^j$ and $L-\lfloor3^j/3\rfloor$.

If the parent second response has that latter support below
$2L-3^j$, the true child first response does too, by the unit identity.
This supplies the square and subtraction steps in a support induction.
The second-response estimates, safety across arbitrary histories,
coverage and decoder optimality remain separate.

## Replay

From `lean/` run

```sh
lake build WittCarryAtlas.Binomial.Child18
lake env lean ../research/chapter18/formal9/Audit.lean
```

The module imports `WittCarryAtlas.Binomial.Parent18`. In
`WittCarryAtlas.Binomial.Child18`, the reconstruction results are
`recover`, `child_only`, `precision`, `truncated`, `candidate` and
`separation`. The support results are `Ladder.square_read`,
`Ladder.square` and `unit_step`. The targeted build passed. All nine
declarations reported exactly `[propext, Classical.choice, Quot.sound]`.
