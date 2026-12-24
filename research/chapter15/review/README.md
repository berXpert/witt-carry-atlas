# Chapter 15 · Cycle one review

[Chapter](../README.md) · [Claims](../../CONJECTURES.md#chapter-15) · [Checks](../../../CHECKS.md#chapter-15-cycle-one) · [Handoff](../../HANDOFF.md#chapter-15)

**At known length a single Witt response recovers the word with one
coefficient per digit.** This is a Lean theorem for every prime. Over
$\mathbb F_3$, the contact classification and strict Cartier gap have
research proofs with finite calculations. Both passed internal mathematical
review. General recovery of the two-run placement from the Cartier orders
remains open.

## Reviewed heads

Each worktree started at fetched `origin/main`
`ab77e8d99a9894a47e1c21fc389733509bce8e9e`. The change since the planning
base `08d0b96` was the integrated Chapter 15 brief, indexes and pilot.
Merge `52a1954113cd5097651a784fce477fe39b2f2e98` includes the base
and all four heads as direct parents. The [combined checks](../../../CHECKS.md#chapter-15-cycle-one)
run from a single checkout.

| Owner | Branch and head | Source |
|---|---|---|
| Astra Lean | `codex/lean-15-1` · `b87572e525bd1f3b2588b4521f56bd1e0cbf0192` | [Reconstruction](../../../lean/WittCarryAtlas/Geometry/Reconstruction.lean) and [verification](../formal/README.md) |
| Vela Researcher | `codex/vela-15-contact` · `83ff56966b0d14a5a588eef93668f0d4374b1094` | [Contact proof](../contact/README.md) and [ledger](../contact/pairs.tsv) |
| Astra Researcher | `codex/astra-15-cartier` · `0dd322b083ad524cc273d0b8fd49e80121f4ec1d` | [Cartier proof](../cartier/proof.md), [seeds](../cartier/seeds.py) and [census](../cartier/rows.txt) |
| Vela Coordinator | `codex/vela-15-review` · `2cebdc30676daff1162c994e519ca93dfdda443a` | [Integral proof](reconstruction.md), [contact extension](residual.md), [Cartier review](cartier.md) |

The proof commit `7dc53542cc97bc3f18d59dccf8390eb1865f7679` contains the
formal statements. To inspect a local source without changing branches,
run e.g. `git show 7dc5354:lean/WittCarryAtlas/Geometry/Reconstruction.lean`.
No result here requires an edit to Chapters 13–14 or to the historical pilot.

## Three measurements on the same inputs

The order of centers in the triples is $0,-1,1$. Individual orders use
$x-a$ throughout, before and after Cartier.

| Input | $d_a$ before Cartier | $c_a$ after Cartier | Orders in $y$ after Cartier |
|---|---|---|---|
| `11211112` | $(108,108,108)$ | $(47,47,53)$ | $(94,94,106)$ |
| `11112112` | $(108,108,108)$ | $(46,46,51)$ | $(92,92,102)$ |

Subtract the second response from the first. The words first differ at
slot 3 with digit difference $2-1=1$. The Lean specialization, the
[original reversal](../baseline/check_reconstruction.py) and two complete
polynomial calculations give leading term $+t^{19644}$. Reversing with
$3^9$ gives order 39. Reversing with $N=19682$ gives 38.
The finite contacts of the difference are $(132,132,126)$, larger than
the orders of either input. The degree identity reads
$$
132+132+126+38+19254=19682.
$$
The three individual orders alone lose information. Cartier distinguishes
these two inputs. The high coefficients recover every word at that length.

## Review scope

* **15.1.** The [independent derivation](reconstruction.md) reverses the
  integral ghosts. The Lean module instead bounds degrees by telescoping
  the powers. I checked the slot convention, cancellation over $\mathbb Z$,
  reduction at two, zero digits, common reversal degree and the empty
  case. `first_difference`, `infinity_order`, `recover_digit`,
  `selected_bijective` and `transcript_lower_bound` apply to actual
  responses or, for the last theorem, any injective fixed-size transcript.
  The [audit commands](../../../CHECKS.md#chapter-15-cycle-one) reproduced
  all 11 public declarations with only `propext`, `Classical.choice` and
  `Quot.sound` in the union of their dependencies. The audit output matched
  the worker’s file. The full Lake build passed 2,420 jobs. The baseline covers 268 words and 5,788 pairs.
* **15.2.** The [full check](check.py) constructs ordinary $t$ polynomials,
  while the worker constructs the reflection quotient at one. Both use
  balanced ghosts, integer packing and base-three translations. For a row
  of length $l$ modulo $M$ the review cube reserves a base greater than
  $l^2(M-1)^3$. Row $i$ retains precision $3^{n+1-i}$, sufficient because
  every later ghost uses it with factor $3^i$. Translation acts on each
  ternary digit independently by $(t+a)^{3^j}=t^{3^j}+a$. I matched all
  3,631 data rows, including the separate long example. The extension
  adds 29,403 pairs at $n=6$, with no collisions. The [output](full.txt)
  lists (count, minimum, maximum, equality count) by increasing $i$.
  The inclusive degrees for $n=2,\ldots,6,9$ are 8, 26, 80, 242, 728
  and 19682. At $n=2$ the pairs `0,1` and `0,2` already have different
  residual degrees, 2 and 0, despite identical $i$. The worker's
  16-coefficient proof rules out further equalities. A [period argument](residual.md)
  with 26 coefficients strengthens the bound to 28. Vela Researcher
  independently reproduced the 32,960 normalized readings by closing
  the transition on 41,943 states.
* **15.3.** The full polynomial check extracts the section of
  $(t^3-t)A$ at exponents $2\bmod3$ globally and verifies commutation with
  all three translations on both anchors and controls. I checked the
  [derivative proof](cartier.md), replayed the worker's seed and ghost
  calculations and used a separate engine through $k=10$. The same
  45 rows through $k=9$ agree on orders, leading trits and both first
  unequal pairs. The two excluded cases show why the restrictions matter.
  The 33 eligible placements through $k=10$ are separated at fixed $k$.
  A single origin order already collides at $k=4$.

## Cycle two decision

Prioritize **15.4, one known erasure**. At known length $m=n-1\ge1$,
allow only predetermined, individual coefficients of $A_w$ and require
recovery after any one position is erased with its index known. At least
$m+1$ readings are necessary by the transcript bound applied to the
survivors. First test whether the existing $m$ readings admit one more
coefficient that separates every fibre obtained by fixing $m-1$ of
them. By bijectivity this is necessary and sufficient for such an
extension. A failure only excludes extending this particular set.
Keep unknown errors and running time separate.

Retain [sharp contact minima](residual.md) starting at $(n,i)=(7,1)$
and [joint placement recovery](cartier.md) starting at $k=12$ as
open problems. The latter needs more than the strict gap. No cycle-two
worktree is allocated here.
