# RR13 · Counting incidences in Lean

Base `a433a1efb1637fab52a91579076d24e4f9c9cc73`, forecast `99c3a2b`.
The [Lean module](../../../../lean/WittCarryAtlas/RR13.lean) uses Std.
Run from the root with the pinned toolchain.

```sh
(cd lean && lean WittCarryAtlas/RR13.lean)
```

Choose the three tests in quotient coordinates 100, 010, 001.
An independent triple can be put in this form by an invertible
change of basis, which preserves whether all three weights vanish at
any given site. Record one triple of weights per occupied site.
Identical weight triples at different sites count separately.

In namespace `WittCarryAtlas.RR13`, theorem `nine` checks that every
nonzero ternary weight triple has nonzero dot product with exactly
nine of the thirteen normalized directions. Theorem `incidence`
sums over a list of such triples. If $n$ sites occur, then

$$
\sum_d |\operatorname{supp}(d)|=9n.
$$

Theorem `joint_bound` takes the [RR12 lower bounds](../../rr12/README.md)
as hypotheses for the thirteen support sizes. It sums their costs
to 327 and concludes $n\ge37$. The normalization argument, arithmetic
image, RR12 hypotheses and attaining construction remain external.
