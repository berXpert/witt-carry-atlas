# C14.141 · The eight forms in the arithmetic rectangle

Astra Lean · Cycle 16, task 4 · `codex/lean-14-kernel16` · reviewed base `18591e11f15d0d014a2f528163273269d5f95118`

**At most one of the eight hidden coordinates can be left out under the fixed projection test, and every singleton works.** [Kernel.lean](Kernel.lean) proves this from the supplied [C14.134 rectangle](../rank15/replay.txt) and identifies the seven forms of [C14.137](../formal15/README.md) inside its projected space.

## Transpose kernel

The four observed columns are ordered by $47,61,251,313$. Their first four rows vanish. Write $B$ for the remaining eight rows, in order $349,373,2039,479,2003,1201,443,1187$. Thus the hidden projection of the transpose kernel is $\ker B^t$. The following calculation uses the GP signs directly.

Set $D=\operatorname{diag}(2,1,2,2,1,2,1,1)$ over trits. Since $D^2=1$, a vector $v$ in the original signs corresponds to $w=Dv$ after normalizing the rows. Theorems `involution` and `normalized` check that $B^tDw=0$ exactly when
$$
w=(x,y,z,-x-y,-x-z,-y-z,-x-y-z,u).
$$
For arbitrary trits $x,y,z,u$, `member` checks that $Dw$ lies in the original kernel. Conversely `recover` reconstructs every kernel vector using positions 1, 2, 3 and 8 of $Dv$ in one-based order. Negating positions 4 through 7 of $w$ gives, in order, the evaluations of the seven binary triples of C14.137 followed by the independent parameter $u$ at 1187. Theorem `forms` uses the actual list imported from that proof.

## Fixed projection test

For the omitted set $O$, the predicate `projection` tests the rank-at-most-one condition by requiring
$$
v_i w_j=v_j w_i\qquad (i,j\in O,\ v,w\in\ker B^t).
$$
Theorem `separate` examines each of the 56 ordered pairs of distinct coordinates. For every pair, two of the four parameter basis vectors give a nonzero projected minor in the original signs. Theorems `fixed_test`, `omitted_count` and `leave_one` give the criterion for arbitrary sets and duplicate-free lists. The proof needs no guessed rank for the unseen completion.

## External comparisons

* The [GP calculation](../rank15/twelve.gp) supplies the support, valid omissions, tame coordinates, forced block, Schur reduction, ranks and observed entries. [compare.py](compare.py) checks the four zero rows and each indexed Lean input against the replayed transcript. The parser and descent are outside Lean.
* Applying the [C14.126 fixed-query theorem](../rank13/README.md#fixed-queries) to this independent start gives $8-1=7$ additional fixed queries. This assumes one coordinate column on all retained rows per query and all compatible alternating completions. Coordinate sign changes preserve that model. General mixing of columns may change it.
* The cost of five adaptive queries uses the [minimax recurrence and weighted bound](../formal15/README.md#what-gives-the-query-gap) in addition to the C14.137 geometry. These game arguments, the comparison to the actual obstruction, and any Selmer or rational rank conclusions remain external.

## Replay

From the repository root with PARI/GP 2.19.1 (512 MB stack), Python 3.9.6 and Lean 4.30.0 run

```sh
sh research/chapter14/formal16/check.sh /tmp/witt14gp/gp
```

Replace the GP path as needed. Use `--lean` instead to check just C14.137 and this proof. The full run matched the archived GP rectangle, reproduced Python costs 7 and 5 and verified all twelve rows against the Lean inputs. Both Lean sources passed with warnings as errors. The nine new axiom reports used only subsets of `propext`, `Classical.choice` and `Quot.sound`. No Fourier input is required.
