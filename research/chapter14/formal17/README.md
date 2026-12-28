# C14.145 · Weighted lines through every reply center

Astra Lean · Cycle 17, task 4 · `codex/lean-14-weight17` · reviewed base `9990d6755e25d3a8f6d28c0b1ebd6e8c8ecd2ef8`

**Every projective center admits a line of maximum weight five in the size-20 construction and six in the size-26 construction.** [Weighted.lean](Weighted.lean) verifies both maxima and supplies the quotient witnesses needed by the [C14.138 strategy](../rank16/README.md#attaining-the-bounds).

## Counting distinct coordinates

Start with the [seven binary forms](../formal15/README.md). Each original coordinate carries a label $(0,q)$, and a second coordinate with the same form carries $(1,q)$. Theorems `copies`, `data` and `multiplicity` check that all labels are distinct, all forms occur, and the largest multiplicity is two. The odd-sum rule uses the sum of the three binary digits as natural numbers. In particular 111 has odd sum three.

| Matrix size | Forms doubled | Plane labels | Hidden count $h$ including one independent label | Maximum line weight $L$ |
|---:|---|---:|---:|---:|
| 20 | 100, 010, 001, 111 | 11 | 12 | 5 |
| 26 | All seven | 14 | 15 | 6 |

The six lines $x=0,y=0,z=0,x=y,x=z,y=z$ cover all centers. Each contains three selected forms, two of odd sum. For example $x=y$ contains 001, 110 and 111. These give five labels under the first rule and six under the second.

Theorem `attain` checks those six lines. Theorem `bound` checks all 26 nonzero normals, counting both representatives of each projective line. Combining these with the [C14.137 cover](../formal15/Plane.lean), `maximum` proves the exact maximum through every center, including centers outside the selected support.

## Quotient and strategy

For each nonzero center $p$, `quotient` returns a maximizing line, a duplicate-free list of its $L$ labels, and a selected form $u$ outside $\langle p\rangle$. For each listed label the underlying form $q$ satisfies
$$
q=ap+bu\qquad(a,b\in\mathbf F_3).
$$
Thus every omitted coordinate becomes zero or proportional to the surviving direction $u$ in the quotient. Both copies count when a repeated form disappears.

Query the independent coordinate first. In the [C14.126 completion model](../rank13/README.md#adaptive-minimax-recurrence), a zero reply functional ends in failure. Otherwise its center specifies the quotient above. By the fixed projection criterion one can leave the $L$ labels unqueried and query the rest. Theorem `counts` checks the arithmetic for each of the six line choices.

| Size $2h-4$ | Fixed $h-2$ | Strategy upper bound $h-L$ | Saving at least $L-2$ |
|---:|---:|---:|---:|
| 20 | 10 | 7 | 3 |
| 26 | 13 | 9 | 4 |

## Verification boundary

The coordinate model, annihilator construction, fixed-query theorem and reply-to-quotient comparison remain research inputs. The maxima refer to these two weighted planes. The [secant and collision argument](../rank16/README.md#forcing-the-plane-bound-despite-collisions) is needed for the earlier-size exclusions and global optimality claims. This Lean proof establishes neither those exclusions nor realization by arithmetic supports.

## Replay

Run from the repository root with Lean 4.30.0 and `Std`.

```sh
sh research/chapter14/formal17/check.sh
```

Both sources passed with warnings as errors. All eight new axiom reports used only subsets of `propext` and `Quot.sound`. The proof uses no GP or Fourier inputs.

Separately, `sh research/chapter14/rank16/check.sh /tmp/witt14gp/gp` passed with PARI/GP 2.19.1 and Python 3.9.6. It reproduced both cost rows and the earlier arithmetic control. Its numerical secant checks remain outside Lean.
