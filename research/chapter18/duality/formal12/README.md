# D12 · The absolute window and its kernel

Base `f8682965edac8ab642cac62745936e7a855e812f` on
`codex/lean-18-dual12`. [Window12.lean](Window12.lean) uses the
[D11 group](../formal11/README.md) of stabilizing tangent jets.
All upper cuts are exclusive. The represented monomial and the
window under test can have different starting degrees.

## Absolute action

Let a = XU belong to Stab(I,e,n), with e ≤ n+1. Keep the coefficients
of U below n+1. For arbitrary J, an absolute window [J,J+w) has
relative length w ≤ n+1. Implement it by jets of length J+w
vanishing below J. The [D7 matrix](../formal7/README.md) carries
cube slots unchanged. These padded slots can start at zero and
never affect a retained entry.

Theorem `gain` proves that substituting XA and XB in an input
divisible by Xᴶ gives identical outputs below J+w whenever A and B
agree below w. Factor the input as Xᴶq. The power difference
and the substituted q difference both gain at least w degrees
before restoring Xᴶ. This gain is why the parameter cut need
not reach the absolute matrix cut. Theorems `stays`, `mulAct`
and `oneAct` give stability, composition and the identity on this
window. Theorem `retained` supplies the concrete matrix entries.

## Exact test

The kernel consists of substitutions fixing **every** window
vector. Fixation of one observed jet may have a larger stabilizer.
Theorem `compressed` gives the following test. For the indices

$$
J \le i < \min(J+3,J+w),\qquad 3\nmid i,
$$

check that $(XU)^i$ and $X^i$ agree at all noncube positions below
J+w. These at most two columns suffice.

To see this, suppose the first three columns agree. Inductively
assume $U=1\bmod X^d$, with d+2 < w. Among J,J+1,J+2 there
is an i with both i and i+d prime to three. Agreement at i+d
forces the degree-d difference of the units to vanish, since
the multiplier there is i. Theorem `deep` therefore gives
$U=1\bmod X^{\max(w-2,0)}$. This already fixes every later
column, by `quiet`. Cube columns impose no condition.

Agreement of U with 1 below w suffices on its own. Conversely the
two-degree loss in the necessary bound is sharp. With I=J=2,
e=w=6 and n=5 the D10 generator at d=4 acts trivially on [2,8)
although U differs from 1 at degree 4. Column 2 is fixed by its
defining constraint, column 3 is a cube and column 4 can only
move at or beyond the cut. The theorem `sharp` checks this witness.

The proof concerns the full projected interval. It does not compute
the action kernel on a smaller sparse subspace or certify orbit
statistics for arithmetic histories.

## Replay

From the repository root use the same Lean 4.30.0 and Mathlib
dependencies as [D11](../formal11/README.md#replay), then run

```sh
bash research/chapter18/duality/formal12/replay.sh
```

The script accepts an absolute path to a compatible populated
`lean/.lake` and builds all local modules in a scratch directory.

D12 passed with warnings treated as errors. All twelve new audits
reported only `propext`, `Classical.choice` and `Quot.sound`.
The check reused the D6–D10 compiled modules after matching their
sources byte for byte and rebuilt D11 and D12.
