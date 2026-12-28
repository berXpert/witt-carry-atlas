# Cycle 41 · Recovering a suffix at a shifted degree

Base `b3fe23e78c8f54234afe098c09cd9bc56cbff045` on
`codex/lean-18-reverse41`. The [Lean module](../../../lean/WittCarryAtlas/Binomial/Reverse41.lean)
iterates the [cycle 40 reverse step](../formal40/README.md) used in
[Paper II §34](../synthetic2/README.md#34-diagonal-recovery-after-a-bounded-shift).

## Exact precision

Start two surviving paths at degrees $d,d'$ and compare j steps.
At index i the first normalized letters are $p_i,p'_i$, the second
constants are $z_i,z'_i$, and the reversed ratios are $R_i,R'_i$.
Assume $z_j=z'_j$. With $2\le k$ and $k+1\le\min(d,d')$,
`iterated` proves

$$
 R_j\equiv R'_j\pmod{T^{k+j}}
 \quad\Longleftrightarrow\quad
 (\forall i<j,\ p_i=p'_i)\ \land\
 R_0\equiv R'_0\pmod{T^k}.
$$

The transfer at index i is available modulo $T^{d+i}$ on the first
path and $T^{d'+i}$ on the second. The proof uses exactly
$k+i+1$ coefficients at that step. Each reversal loses one.
Matching letters and the common destination determine all earlier
constants by subtraction. For $k=2$ the initial ratios therefore
agree automatically through degree one. The theorem `suffix` gives
an equivalence between matching the j letters and matching the
terminal ratio **through degree j+1**. Final degree $D=d+j$
allows $j\le D-3$ when the starting state is stable.
This comparison alone does not produce distinct realizable paths
witnessing sharpness.

## Sparse arrays and diagonal entry

`Entry d U V` requires positive d, a first polynomial U of degree
exactly d, and V vanishing at and above d. `Stable` additionally
requires $V_{d-1}=r(z)U_d$, with $r(0)=1$ and $r(\pm1)=-1$.
`Entry.next` proves stability one step after entry for any nonzero
first letter and the survival multiplier $e(w)=[w\ne0]$ at destination
w. The first degree increases by one. `Run.stable` iterates this
rule, so any deficit relative to pair count stays fixed.

`Run` assumes the affine sparse updates, arbitrary correction constants
at each step, nonzero first letters and $z_{i+1}=z_i-p_i$.
`quotient_exists` constructs finite polynomial quotients for a unit
denominator. `ratio` uses a representative after reflecting at the
actual degree. Its fallback at a zero denominator is never needed
under entry. `Run.track` derives the required ratio windows from
the arrays. The theorem `array_suffix` applies the suffix equivalence
directly to two runs beginning at stable degrees at least three.

For diagonal inputs the word-level argument must supply the entrance
and survival conditions. In particular, entry at positive degree at
most two ensures stability by degree three. The five-unit seed table,
entrance time, deficit classification, and identification of surviving
arithmetic paths with these affine updates remain external inputs.

## Replay

Run from the repository root with the pinned dependencies installed.

```sh
cd lean
lake build WittCarryAtlas.Binomial.Reverse41
lake env lean ../research/chapter18/formal41/Audit.lean
```

The [audit](Audit.lean) prints the dependencies of 17 declarations.
The targeted build passed and the axiom dependencies were contained
in `propext`, `Classical.choice` and `Quot.sound`.
