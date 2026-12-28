# D7 · From substitution matrices to the stabilizer step

Base `bec6f05ab89349c6ddc754c8e1d5fb21085d2f41` on
`codex/lean-18-dual7`. [Matrix7.lean](Matrix7.lean) instantiates
the [D6 extension step](../formal6/README.md) for projected polynomial
substitution over the ternary field. Degrees are absolute, with
exclusive precision m.

## The concrete action

For a polynomial r put $f=X(1+Xr)$. The column indexed by i is the
coefficient vector of $f^i$. It vanishes below i, has diagonal entry
one, and at degree k ≥ i has entry $[X^{k-i}]\,(1+Xr)^i$
(`triangle`, `diagonal`). A cube column vanishes on every noncube
row (`cubeColumn`). Theorem `projected` computes each retained reading
by summing over the noncube columns. Thus for a head at j, row j+k
and column j+l with l ≤ k, the entry is $[X^{k-l}]\,(1+Xr)^{j+l}$.

The implementation keeps m positions and carries the cube entries
unchanged. Setting them initially to zero gives the projected action
with zero padding. Even if nonzero they cannot affect a retained
reading. Agreement on noncube degrees is equivalent to differing by
a cube modulo $X^m$ and persists under substitution (`description`,
`descend`). Hence truncating and padding between two steps gives the
correct composite on retained rows. Theorem `matrixEq` identifies the
padded operation on all vectors with D6's unit lower triangular matrix.

## Applying D6

For a supplied group G, `Parameters` requires tangent representatives
$f_g$ with $f_1=X$ and $f_{gh}=f_h(f_g)$ modulo $X^m$. This order
makes the operator at gh the product of the operators at g and h.
Theorem `compose` and definition `action` verify the D6 action laws.
The filtered coordinates are coefficients of $f_g-X$ below m, extended
by zero. If $f_h-X$ starts at or above k, composition with $f_g$
preserves its coefficient at k (`firstFixed`). Thus the coordinates
add at a first changed degree, as required by D6's `Filter`.
A relative parameter degree d in [D4](../orbit4/README.md) corresponds
to absolute degree d+1 here.

At a retained k, if G fixes the prefix before k, `retained` tests
fixation through k on every continuation using a single substituted
polynomial coefficient. Theorem `corrected` identifies all elements
preserving that extended prefix with unique corrected products having
pivot exponent zero. It assumes the supplied group's order is $3^n$,
n generators have strictly increasing first changed degrees below m,
and a last moving generator has been selected.

This establishes the matrix link. Constructing and counting the
initial stabilizer, verifying sparse implementation and numerical
inputs, and deriving the jets from words remain separate tasks.

## Replay

From the repository root with Lean 4.30.0 and pinned Mathlib run

```sh
(cd lean && lake exe cache get Mathlib.Algebra.BigOperators.Fin Mathlib.Data.Fintype.Prod Mathlib.Data.Fintype.Pi Mathlib.Algebra.Field.ZMod Mathlib.Algebra.Polynomial.Expand Mathlib.Algebra.Polynomial.Div Mathlib.Tactic.Ring)
bash research/chapter18/duality/formal7/replay.sh
```

The script optionally accepts an absolute path to a matching built
`lean/.lake`. It compiles both files in a fresh temporary directory.

Replay passed. All 13 new axiom audits and the 10 inherited D6
checks reported only `propext`, `Classical.choice` and `Quot.sound`.
