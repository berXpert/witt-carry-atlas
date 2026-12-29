# RR21 · Exactness of the compatibility sequence

Base `04b68cb1bff8db31a2722dd879b0a0328184b9a5`. The
[Lean module](../../../../lean/WittCarryAtlas/RR21.lean) imports only Std.
Run from the repository root with the pinned toolchain.

```sh
(cd lean && lean WittCarryAtlas/RR21.lean)
```

In namespace `WittCarryAtlas.RR21`, V is the space of functions from an
arbitrary index type M to the ternary field. Take I and J containing zero
and closed under subtraction. The module constructs the quotients by
the relation that two representatives differ by an element of the
corresponding subspace. It constructs both arrows in
$$
0 \longrightarrow V/(I\cap J)
\xrightarrow{[x]\mapsto([x],[x])}
V/I\times V/J
\xrightarrow{([x],[y])\mapsto[x-y]}
V/(I+J) \longrightarrow 0 .
$$

* `injective` proves that the diagonal map is injective.
* `surjective` proves that every obstruction has a preimage.
* `kernel` proves that a pair has zero obstruction exactly when a common
  representative exists. Given $x-y=u-v$ with $u\in I$ and $v\in J$,
  the proof uses $x-u=y-v$.

The quotient lifts check independence of both representatives.
No dimensions or numerical ranks are assumed.

To apply this to the [compatibility complex](../../ASSESSMENT.md), take
M to index the monomials of degree d in the homogenized variables, and
I and J to be the degree-d pieces of the two homogeneous vanishing
ideals. These choices, the identification of the quotients with
readings, linearity and the passage to dimensions are mathematical
interpretations outside the module. The carry equations, predictions
and finite experiments are also external to Lean.
