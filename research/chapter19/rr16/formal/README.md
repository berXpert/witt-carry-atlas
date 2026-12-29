# RR16 · Transverse moments in Lean

Base `935933accc65f414e0e78d185564e4c640705f20`, [forecast](../forecast.md)
`f95e2b9`. The [Lean module](../../../../lean/WittCarryAtlas/RR16.lean)
uses Std. From the repository root with the pinned toolchain run

```sh
(cd lean && lean WittCarryAtlas/RR16.lean)
```

For a point $p$, a prescribed direction $d$ and the distinguished
coordinate $u$, define the transverse value $T(p)=p-p_u d$.
Use $u=U_{27}$ and $d=e_{U_{27}}-e_{V_{27}}$ from
[RR15](../../rr15/README.md) in the application. The three vector theorems
in namespace `WittCarryAtlas.RR16` work for arbitrary coordinate types
over the ternary field.

* `pair_constant` takes a nonzero weight and its opposite. If their
  weighted sum of transverse values vanishes, the two values coincide.
* `triple_constant` takes the transverse values in order of $u=0,1,2$.
  The uniform nonzero weights and a second row $(b,c,e)$ both annihilate
  these values. Assuming $b+c+e=0$ and $c+2e\ne0$, the values coincide.
  The first moment condition makes the second row independent of the
  uniform row.
* `aligned` deduces $p-q=(p_u-q_u)d$ from $T(p)=T(q)$. Thus when
  the two coordinates differ, their normalized difference is $d$.

Two scalar selector lemmas check the indicator of $x=h,w=b$ for
nonzero x and h. On the opposite-sign sector, `opposite_selector`
uses $q=-xw^2$. On the equal-sign sector, `equal_selector` assumes
that the target half has $w$ in the pair $b,c$ with $b\ne c$.
Both proofs check all ternary inputs by kernel reduction.

The vector hypotheses concern each group separately. The arithmetic
derivation of these hypotheses, the group counts and membership of
any missing third point in the image remain external to Lean.
