# RR39 formal boundary

Base `8dbe651e0d8c6e6cc7f5a35f93fd3d0a8e28f4b1` on `codex/lean-rr39`.

[RR39.lean](../../../../lean/WittCarryAtlas/RR39.lean) compares two ternary
compatibility quotients in one degree. Write the child coefficient space
as $U\oplus V$, with $U$ the old coordinates. Let $P\subset U$ and
$C\subset U\oplus V$ denote the parent and child equation spaces. The
hypothesis is $(x,0)\in C$ for every $x\in P$. In monomial coordinates
this follows if each child chart projects into its parent and each
equation space is the sum of the grid and residual vanishing spaces.
A zero section of the charts is unnecessary.

Let $D=\{x:(x,0)\in C\}$ and $T=\pi_V C$. Lean verifies injectivity,
both image/kernel identities and surjectivity in

$$
0\to D/P\to U/P\to (U\oplus V)/C\to V/T\to0
$$

via `includeLoss_injective`, `exact_parent`, `exact_child` and `gain_onto`.
The middle and last maps preserve subtraction by `lift_minus` and
`gain_minus`. For $C=G+R$, `contracted_join` describes $D$ by taking
differences of old parts of grid and residual equations with identical
new parts. By `tails_join`, $T$ is the sum of their projected spaces.

Equivalently, when the residual projects onto its parent, use a basis
of child residual readings extending the pulled-back parent basis.
Then $U$ consists of parent readings and $P,C$ are the respective
spaces of readings of grid equations. In finite dimensions the sequence
gives the change in defect as $\dim(V/T)-\dim(D/P)$. This dimension
step, the offset 54 to 57 chart hypotheses, the carry calculation and
the numerical predictions are outside the Lean proof.

## Replay from the repository root

```sh
(
set -e
cd lean
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
mkdir "$tmp/WittCarryAtlas"
export LEAN_PATH="$tmp"
for mod in RR21 RR22 RR32; do
  lean -o "$tmp/WittCarryAtlas/$mod.olean" "WittCarryAtlas/$mod.lean"
done
lean WittCarryAtlas/RR39.lean
)
```

An audit with `#print axioms` on all eight named results reported only
`propext` and `Quot.sound`.
