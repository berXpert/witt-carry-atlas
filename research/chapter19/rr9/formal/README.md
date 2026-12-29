# RR9 · Complementary counts and signed moments in Lean

Base `7ffdc2cdfb7a083115427b62363dfc325aa179c4`.
[Lean module](../../../../lean/WittCarryAtlas/RR9.lean) ·
[RR8 image geometry](../../rr8/image/README.md)

Namespace `WittCarryAtlas.RR9` uses a list of coordinate types.
A binary coordinate takes values 1,2 and has exponent cap 1.
A ternary coordinate takes values 0,1,2 and has cap 2.
Let T be the sum of caps. The recursive count N chooses an allowed
first exponent and reduces the available degree by that exponent.

- `complementary` proves $N(d)+N(T-1-d)=|X|$ for every list of
  coordinate types and every integer cutoff, including negative ones.
  The induction pairs the exponent i with its complement in the cap.
- `box_counts` specializes to two binary and eight ternary coordinates,
  giving $N(d)+N(17-d)=26244$.
- `weighted` sums over the actual coordinate choices with weight the
  product of the binary coordinates. In the RR8 geometry this is
  $x\Delta$. Theorems `factor` and `orthogonal` split monomial
  evaluation into local moments and show vanishing below T.
  In particular `weighted_zero` proves vanishing on every ten-variable
  monomial of degree at most 17. The factored moment of the top
  monomial is 1 by `box_top`.

For the pooled image, let H denote the rank and r the additional
rank beyond the box. Under the input $H(d)=N(d)+r(d)$, `corrected`
adds the two residual terms to the box count. If $r(d)=132$ for
$d\ge6$, `pooled` yields
$$
 H(d)+H(17-d)=26376+r(\min(d,17-d)).
$$
Indeed at least one of the two arguments exceeds 6.

The identification of the jet image with the box and residual set,
the monomial basis argument for evaluation rank, and the residual
rank computation are external inputs. Lean checks the counting,
monomial sums and conditional correction independently of that census.

Replay from the root with the pinned Lean toolchain and Std.

```sh
(cd lean && lean WittCarryAtlas/RR9.lean)
```
