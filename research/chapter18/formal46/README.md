# Cycle 46 · Recovering a ratio from one chosen low input

Base `f8682965edac8ab642cac62745936e7a855e812f` on
`codex/lean-18-reverse46`. The [Lean module](../../../lean/WittCarryAtlas/Binomial/Reverse46.lean)
checks the chosen-probe argument of [Paper II §46](../synthetic2/README.md#46-one-input-identifies-the-reading).

## Result

For two surviving [Reverse45 paths](../formal45/README.md) with
the same length j and terminal constant, `probe_iff` proves

$$
 F_s(u_*)=F_t(u_*)\quad\Longleftrightarrow\quad
 R_s\equiv R_t\pmod{T^{j+2}}.
$$

Here $m\ge j$ is the observed width, the input $u_*$ has first
positive X slot one and every other positive slot zero, and each
ratio uses its own stable degree. In particular m=j suffices.
The converse uses no evaluation at the zero input.

## Proof and precision

The infinite sequence in `run` uses index i for slot $i+1$.
`truncate` identifies every finite truncation with the existing
affine permutation. After n steps all slots above $n+1$ vanish,
the top X coefficient is nonzero, and the corresponding Y
coefficient vanishes. The input at degree one is the probe itself,
so at the first step `entrance` reads the letter directly from
$Y'_1$. For the d-th step `restore` gives

$$
 X'_{d+1}=(1+e(w))Y'_d.
$$

For $d\ge2$, `read_last` uses the preceding adjacent-slot identity
and the local ternary calculation to recover the letter from w and
the three visible coefficients $Y'_{d-1},X'_d,Y'_d$. The decoder
uses the restored value in the determinant quotient of §46.
The induction in `recover` cancels the last permutation at the
same finite width, recovers the predecessor constant and repeats.
The ratio equivalence then follows from [Reverse41](../formal41/README.md)
and the forward equality of low actions.

## Interface

The recovery of letters only needs nonzero first labels, the signed
constant update and the specified low action. The comparison with
actual ratios uses stable entry at degree at least three and the
normalized affine updates of Reverse45. The ghost-to-seed check and
the realization of paths by actual word prefixes remain external.
In particular this is an abstract evaluation at a fixed input.
To perform it on actual words, the prefix support must supply that
input at each required signed state. There is no minimal-width claim.

## Replay

Run from the repository root with the pinned Lean dependencies.

```sh
cd lean
lake build WittCarryAtlas.Binomial.Reverse46
lake env lean ../research/chapter18/formal46/Audit.lean
```

The targeted build passed. The [audit](Audit.lean) checked 19 public
declarations with dependencies within `propext`, `Classical.choice`
and `Quot.sound`.
