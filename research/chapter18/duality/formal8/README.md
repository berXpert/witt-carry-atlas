# D8 · The aligned shift under normalization

Base `b3fe23e78c8f54234afe098c09cd9bc56cbff045` on
`codex/lean-18-dual8`. [Shift8.lean](Shift8.lean) checks the
restoration step of [D7](../orbit7/README.md#returning-to-canonical-coefficients)
over the ternary field. Upper precisions are exclusive.

## Input to the theorem

Write $E=aX^I V$, $f=XU$ and $D=10M+l-i$, the shift called K
in D7. The polynomial jets U,V have constant coefficient one.
Here $I=4M+i$ is prime to three. The `Normal` hypothesis is
$$
U^I V(f) = 1 \pmod{X^w},\qquad 2\le w.
$$
It expresses the inverse parameter normalization of the chosen
E representative. In particular $U_1=-V_1/I$ by `inverseLinear`.
For an arbitrary polynomial R and scalar ρ put
$A=R-ρX^D E$. Theorem `restore` gives
$$
[X^{I+D+t}]R(f)=[X^{I+D+t}]A(f)+ρa[X^t]U^D,
\qquad 0\le t<w.
$$
This step uses the normalization through width w. Only its linear
coefficient is needed to compute the resulting shift correction.

## Two shifts

For $D=729j$ we have $U^D=(U^j)(X^{729})$ by Frobenius.
Below 1458 the only possible terms are the constant one and
$jU_1$ at 729. Theorem `d7` specializes this through the following
windows for $M=6561$, with an integer inv satisfying
$I\,\mathrm{inv}\equiv1\pmod{729}$ as in [the reader](../orbit7/read.cpp).

| l−i | D | j | D7 widths | Extra coefficient at 729 |
|---:|---:|---:|---|---|
| 4374 | 69984 | 96 | 1387, 1379 | 0 |
| 2916 | 68526 | 94 | 757, 1159 | $-ρaV_1\,\mathrm{inv}$ |

The head term at t = 0 is ρa in both branches. Width w must
exceed 729 to read the correction. The lemma `cubeInvisible`
also checks that multiplying a cube by a shift divisible by
three and substituting f adds nothing in any noncube slot.

The result concerns restoration after the aligned difference has
been computed. The word equations, the padding cancellation that
produces A, construction of U, the residue recursion, and the
finite orbit classification remain outside this proof.

## Replay

From the repository root with Lean 4.30.0 and pinned Mathlib run

```sh
(cd lean && lake exe cache get Mathlib.Algebra.Field.ZMod Mathlib.Algebra.Polynomial.Expand Mathlib.Algebra.Polynomial.Div Mathlib.Tactic.Ring Mathlib.Tactic.NormNum)
bash research/chapter18/duality/formal8/replay.sh
```

An optional argument to the script gives the absolute path of
a matching populated `lean/.lake`. No project-wide build is needed.

Replay passed. Each of the eleven axiom audits reported only
`propext`, `Classical.choice` and `Quot.sound`.
