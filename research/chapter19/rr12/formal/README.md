# RR12 · Translation of the pairings and grid moments

Base `4418171b19f03284e98757802b870412baf89a27`.
[Lean module](../../../../lean/WittCarryAtlas/RR12.lean) ·
[RR11 readings](../../rr11/README.md#3-three-readings-that-escape-every-twelve-point-test) ·
[Moment bounds](../../rr11/review/README.md#lower-bounds-for-arbitrary-cubic-tests)

## Moving between directions

On the residual piece write $y=U_9$, $z=U_0$ and $u=U_{27}$ in
offset coordinates. For an arbitrary list of weighted sites,
let brackets denote weighted sum. Theorem `quadratic` in
`WittCarryAtlas.RR12` proves
$$
 [y(u+t)^2] = [yu^2] + 2t[yu] + t^2[y].
$$
Theorem `linear` gives the corresponding identity for $[f(u+t)]$.
Under the hypotheses $[y]=[z]=0$, theorem `translate` sends the
triple $(A,B,C)$ to $(A+2tB,B,C)$. If $B$ is nonzero,
`shift_iff` gives the unique $t=2B(A'-A)$ producing a desired $A'$.
If $B=0$ then translation leaves the entire triple unchanged.

For an actual test, translating the entire support by a fixed vector
preserves cubic annihilation by affine substitution. To apply this
argument one must check that the translated sites remain in the image,
keep their grid or residual designation, and preserve y and z.
In particular, adding t to $U_{27}$ and subtracting t from $V_{27}$
need not preserve the full image. The mass and membership checks
are external to these identities.

## Why C forces four grid moments

Let $D=U_0-V_6$ and let $p,q,r,s$ be the four grid sums of weighted
u in $(x,D)$ order $(++,+-,-+,--)$, with $x=U_{-2187}$.
The RR11 argument gives orthogonality to $1,x,xD$ and cancellation
of the global $Du$ moment with residual contribution C. Theorem
`grid_moments` solves these four equations over the ternary field.
$$
 (p,q,r,s)=(-C,C,-C,C).
$$
Consequently a nonzero C requires all four grid blocks. With zero
weight sum per block, each requires at least two sites. The input
equations, mass argument, support bounds and witness verification
remain external to Lean.

Replay from the root using the pinned Lean toolchain and Std.

```sh
(cd lean && lean WittCarryAtlas/RR12.lean)
```
