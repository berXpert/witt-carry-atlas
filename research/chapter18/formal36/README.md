# Cycle 36 · Joint interpolation for midpoint triples

Base `b14612eed364c772da6818fade787834ab8d18c2` on
`codex/lean-18-interpolate36`. The [Lean module](../../../lean/WittCarryAtlas/Binomial/Interpolate36.lean)
formalizes the three-pair matrices and interpolation in
[mid35](../mid35/README.md#three-pair-matrices).

## Two readings

For every $n\ge0$, `readBoth` sends a polynomial $f$ to
$(f\bmod x^n, f(1))$. Both readings take the original polynomial.
Evaluation at one would be ill-defined on the first quotient.
The product algebra has dimension $n+1$. By `reciprocal`, the image of
$1+x$ has inverse $T=((1+x)^{-1},-1)$.
The element $(T-1)^n=(0,1)$ projects onto the midpoint, including
when $n=0$ and the sparse quotient is trivial. Inside the generated
subalgebra, iterate $w=(1-T)w+(1-T)(1,0)$ for $w=(x,0)$.
After $n$ iterations the remainder vanishes by the projector identity.
Thus $T$ generates both components.

`powers`, `powers_dim` and `interpolation` give a power basis and
a bijection from $n+1$ trits to the product. The theorem `choices`
states this bijection in terms of the same Horner evaluation used
in the block calculation. There are $r=n+1$ heights, including
the case $r=1$ with only the midpoint to set.

## Actions and scope

* `affine_triple` takes the prescribed updated constants
  $-\ell,\ell,0$ and $\ell^2=1$ in characteristic three. It cancels
  the sparse translation to give $L_0L_bL_a$. The three specializations
  `triple_H`, `triple_J` and `triple_mix` verify both coordinates.
  `read_triple` transports the polynomial matrix action to both readings.
* `swapped` checks the single-copy difference. `height_formula` handles
  two copies with the first zero, one or two reversed. `variation` handles
  a nonempty list of choices with H between heights. If $R(1+x)=1$,
  adding $z$ to the initial first coordinate and using choices $c$
  instead of zeros changes only the first output by
  $W_r((1+x)z+x^3Y\sum_i c_iR^i)$ using `value_sum`.
  The weight starts at $(1+x)^5$ and gains $(1+x)^8$ per extra height.
  In the joint algebra take the slot to be `readBoth n X` and $R=T$.
* This proof assumes the affine sparse rule with the stated constants
  and the homogeneous midpoint rule at one. Their identification with
  actual arithmetic words remains in [mid35](../mid35/README.md).
  In particular the seed prescription subtracts one from the first
  output of the **second** pair. The homogeneous propagation from five
  units onward does not cover that exception. The 16-pair prefix table,
  passage from normalized choices to higher slots at larger precision,
  and full exact-length coverage are outside this Lean result.

## Replay

From the repository root with the pinned dependencies installed, run

```sh
cd lean
lake build WittCarryAtlas.Binomial.Interpolate36
lake env lean ../research/chapter18/formal36/Audit.lean
```

The targeted build passed. The [audit](Audit.lean) checked 35 declarations
with dependencies contained in `propext`, `Classical.choice` and `Quot.sound`.
