# D6 · One stabilizer step in Lean

Base `7cdce93296cfdcdda6d155769062822e25d3fe10` on
`codex/lean-18-dual6`. [Step6.lean](Step6.lean) formalizes the
[one-slot extension test](../orbit4/README.md#2-a-complete-test-by-successive-readings)
used in [D5 elimination](../orbit5/exact.py).

## The current slot

Index retained slots in increasing order. Work with a finite group G
acting on trit vectors. The hypotheses on the action are compatibility
with multiplication and dependence of each slot's **change** only on
earlier entries. The latter holds for a unit lower triangular matrix
by `matrixLower`. The group may act with a kernel.

Suppose every g fixes the entries of v strictly before k. The displacement
$δ(g)=(gv)_k-v_k$ is additive under multiplication (`displacement`).
On **any** vector with that earlier prefix, fixing the prefix including k
is equivalent to δ = 0 (`extension`). Moreover two group elements x and
y give the same k-th trit exactly when $xy^{-1}$ lies in this kernel
(`continuation`). Thus the next stabilizer connects the continuations
of an attained choice. A moving p reaches any trit y by the power
$(y-v_k)δ(p)$, represented by 0, 1 or 2 (`attain`).

## Why dropping a generator works

Keep the filtered parameter group separate from its action matrices.
Assume a family of trit coordinates vanishing on the identity, additive
at degree d on products whose two factors both vanish below d.
Assume n elements with strictly increasing first nonzero degrees and
group size $3^n$. No commutativity is assumed.

* `recover` reads the first exponent of an ordered product from its
  first possible nonzero coordinate. Cancellation and induction give
  injectivity. Counting makes the products bijective (`normal`).
* If all n displacements vanish, the slot is forced (`forced`).
  Otherwise take the last moving index p. Left multiply every other
  generator i by the pivot raised to $-δ(g_i)δ(g_p)$. This kills its
  displacement. Later generators stay unchanged and the earlier
  leading degrees survive (`leading`).
* For the counting argument keep the pivot in the list temporarily.
  All corrected products are still unique and exhaustive. Their
  displacement equals the pivot exponent times its original movement.
  Thus each kernel element has a unique corrected expression with
  pivot exponent zero (`kernel`). Omitting that factor gives the
  algorithm's dropped list. The separate `indexThree` theorem gives
  the factor of three directly by a bijection with trits times the
  kernel.

The group size, filtered coordinates, action compatibility and prefix
condition are inputs to this step. This file does not construct the
initial substitution group, verify numerical matrices, establish a word
equation, or certify the D5 thresholds. It uses Mathlib only and has no
dependency on a project-wide Lean build.

## Replay

From the repository root with the pinned Lean 4.30.0 and Mathlib run

```sh
(cd lean && lake exe cache get Mathlib.Algebra.BigOperators.Fin Mathlib.Data.Fintype.Prod Mathlib.Data.Fintype.Pi Mathlib.Algebra.Field.ZMod)
bash research/chapter18/duality/formal6/replay.sh
```

The script also accepts the absolute path to a matching populated
`lean/.lake` as its first argument.

Replay passed with Lean 4.30.0. The ten axiom audits each reported
only `propext`, `Classical.choice` and `Quot.sound`.
