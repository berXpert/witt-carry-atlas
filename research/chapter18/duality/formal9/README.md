# D9 · Constructing the normalizing jet

Base `4a3ef22d95360e1f5dc652f12b6bd0bc33feb470` on
`codex/lean-18-dual9`. [Normal9.lean](Normal9.lean) constructs the
polynomial jet required by [D8](../formal8/README.md) over the ternary
field. Precision w excludes degree w.

Given a polynomial V with $V_0=1$, an index I prime to three and
$w\ge2$, the construction returns the unique polynomial U supported
below w with $U_0=1$ and
$$
U^I V(XU) = 1 \pmod{X^w}.
$$
Thus substituting $XU$ into $aX^I V$ gives $aX^I$ below $I+w$.
The normalization applies to the chosen representative before
discarding cube slots. Uniqueness for a projected orbit alone would
fail in the presence of a stabilizer.

## Lifting one coefficient

Write $e(U)=U^I V(XU)-1$. For any W and U with constant one,
`slope` proves $e(W)-e(U)=(W-U)P$ with $P_0=I$ in the field.
The difference of the powers contributes I at the constant term.
The difference from composing V has an extra factor X.

When W and U agree below n, `changeAt` proves the two errors agree
there and differ at n by $I(W_n-U_n)$. Starting from 1, add
$-e(U)_n X^n/I$ at each degree n from 1 through w−1. Theorem
`step` lifts the cut by one. Theorem `valid` tracks the explicit
polynomial `build I V n` through degree n inclusive. Theorem
`construct` packages `build I V (w-1)` in D8's `Shift8.Normal`.

## Uniqueness and use

* `rigidity` reverses the coefficient argument by induction.
  Agreement of errors forces agreement of the corresponding units
  through the same precision. Theorems `unique`, `support` and
  `uniqueShort` prove uniqueness modulo the cut, the degree bound
  and equality of short representatives.
* `compatible` allows different widths and inputs. If V and another
  input agree below the shorter width, so do the normalizers.
* `restoreD7` applies D8 to the constructed jet for both shifts,
  69984 and 68526, at all widths from 2 to 1458. It retains the
  integer inverse condition modulo 729 used by the D7 reader.

These are polynomial theorems. They do not verify the word equations,
the padding cancellation, the numerical residue recursion or a census.
The construction determines a finite jet mathematically and makes no
claim about execution cost at the D7 cuts.

## Replay

From the repository root with Lean 4.30.0 and pinned Mathlib run

```sh
(cd lean && lake exe cache get Mathlib.Algebra.Field.ZMod Mathlib.Algebra.Polynomial.Expand Mathlib.Algebra.Polynomial.Div Mathlib.Tactic.Ring Mathlib.Tactic.NormNum)
bash research/chapter18/duality/formal9/replay.sh
```

The script accepts an optional absolute path to a matching populated
`lean/.lake`. It builds D8 and D9 in a fresh temporary directory.

The eleven D8 and eleven D9 axiom checks each reported only
`propext`, `Classical.choice` and `Quot.sound`.
