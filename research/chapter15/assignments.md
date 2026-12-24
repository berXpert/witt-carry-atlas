# Chapter 15 · First cycle assignments

[Research plan and notation](README.md) · [Working agreements](../../AGENTS.md) · [Claims](../CONJECTURES.md#chapter-15) · [Checks](../../CHECKS.md#chapter-15-baselines)

**Historical brief.** All three assignments have been run in the listed worktrees. See the [cycle review](review/README.md) before reusing the prompts. Vela coordinates integration and the shared documentation. Each worker commits only inside the stated scope.

| Owner | Assignment | Branch | Worktree |
|---|---|---|---|
| Astra Lean | [15.1 Reconstruction](#astra-lean) | `codex/lean-15-1` | `../witt-lean-15-1` |
| Vela Researcher | [15.2 Local–global contact](#vela-researcher) | `codex/vela-15-contact` | `../witt-vela-15-contact` |
| Astra Researcher | [15.3 Cartier separation](#astra-researcher) | `codex/astra-15-cartier` | `../witt-astra-15-cartier` |

## Start a new thread

Copy this request into the coordinating thread. If the plan is still on its preparation branch, read it from the primary checkout using the sibling `../witt-vela-chapter15/research/chapter15/`. The plan is a brief. The research uses the integrated sources on fetched `origin/main`.

~~~text
Start Chapter 15, cycle one, as Vela coordinator. Read AGENTS.md, research/chapter15/README.md and research/chapter15/assignments.md. If the chapter documents are pending, read them from ../witt-vela-chapter15 instead. Check the primary checkout and existing worktrees, fetch origin, and record one common integrated origin/main SHA. Launch three parallel assignments as specified in the brief, each on its own branch and worktree. Astra Lean owns 15.1, Vela Researcher owns 15.2 and Astra Researcher owns 15.3. Keep the Chapter 13–14 manuscript unchanged. Independently review the first-difference argument and reconcile the shared example. Report branches, SHAs, checks, counterexamples and unresolved assumptions. Keep commits local pending publication and integration instructions.
~~~

If starting separate threads instead, give each worker the common SHA and its prompt below. Give each worker the absolute path to the brief when it is outside the research base. Use only one launch method. Check for an existing assignment before creating a checkout. Read the [branch procedure](../../AGENTS.md) first. Stop on unexpected edits or divergence. The planning base is recorded in the [plan](README.md). If the fetched base has advanced, compare relevant changes and resolve any dependency before starting. Never use a historical pilot branch as the research base.

## Astra Lean

~~~text
Own 15.1 on codex/lean-15-1 in ../witt-lean-15-1. Read the Chapter 15 plan and LEAN-PLAN.md. Prove the first-differing-slot formula for the genuine final Witt response over every prime field, then derive injectivity of the selected coefficients. Work independently of the two research investigations. Commit your results and report exact theorem statements, assumptions, axiom checks and any first unresolved lemma.
~~~

**Files.** New modules under `lean/WittCarryAtlas/Geometry/` beginning with `Reconstruction.lean`, their import in `lean/WittCarryAtlas.lean`, the appropriate entry in `lean/STATUS.md` and verification records in `research/chapter15/formal/`. Only this assignment edits Lean.

**Starting points.** [Integral top term and reduction](../../lean/WittCarryAtlas/Witt/Nonvanishing.lean), [integral words](../../lean/WittCarryAtlas/Witt/IntegralWord.lean), [degree comparisons](../../lean/WittCarryAtlas/Witt/RowDegree.lean) and [shared verification rules](../../LEAN-PLAN.md#shared-verification-rules).

1. State the first difference for equal-length words. Match zero-based list index `i-1` with Witt slot $i$. Check zero digits, both endpoints, the vacuous empty case and $p=2$.
2. Prove the integral degree and coefficient induction. Then transport it to the field, showing the top term survives. Include the nonzero conclusion and the reversed-order interpretation if feasible.
3. Deduce selected-coefficient injectivity for known length. Keep algorithmic runtime and query optimality separate. If blocked, deliver the strongest independently compiled lemma and the exact remaining goal. Do not assume the desired recurrence.
4. Run `(cd lean && lake build)`, `python3 check.py` at the root and `#print axioms` on all public claims. Give the axiom command and output, and distinguish a module build from a full build.

## Vela Researcher

~~~text
Own 15.2 on codex/vela-15-contact in ../witt-vela-15-contact. Read the Chapter 15 plan. Measure the contact of differences of equal-length ternary responses at 0, −1, 1 and infinity. Classify the cases of equality in the degree bound where possible, and find or refute a restriction specific to Witt words. Measure degrees independently of C15.1. Commit the evidence and report exact coverage and the first unresolved case.
~~~

**Files.** `research/chapter15/contact/` only. Use [three-point geometry](../../geometry/three-points.md), [independent local ghosts](../geometry/vela/two-run/README.md) and [reflection](../../lean/WittCarryAtlas/Geometry/Reflection.lean) as references.

1. Establish C15.3, treating $\Delta=0$ separately. For $n=2,3,4,5$, enumerate every unordered pair of distinct ternary words of length $n-1$ including zeros. The expected pair counts are 3, 36, 351 and 3,240 respectively. Record actual lengths, pair counts, collisions, first differing index, all four orders and residual degree. Give a reproducible summary by $(n,i)$ with minima, maxima and witnesses.
2. Compare to invariant polynomials using $z=(t-1)^2$. State exactly which constraints follow solely from symmetry and elementary degree accounting. Check the two eight-digit words separately using complete polynomials or fresh centered computations. Report any unresolved contact as a lower bound with its inclusive cutoff.
3. Seek an equality family, a sharpened bound with proof, or a smallest counterexample to a precise strengthening. Supply a short replay and independently check at least one extremal pair. Record which formulas would additionally use C15.1.

## Astra Researcher

~~~text
Own 15.3 on codex/astra-15-cartier in ../witt-astra-15-cartier. Resume the finite-field Cartier problem from the Chapter 15 plan and the 13.20 note. Reproduce the baseline, then prove or refute c0 < c1 on the exact eligible two-run domain. Test recovery of the placement as a separate question. Commit a proof or obstruction, a reproducible checker and the exact evidence limits. Leave Lean and the historical pilot untouched.
~~~

**Files.** `research/chapter15/cartier/` only. Read the [13.20 replay and derivative reduction](../cyclotomic/continuation/cartier.md), [G4 proof](../geometry/two-run-excess-review.md#equality-criterion) and [G4–G5 review](../geometry/astra/g4-g5/README.md).

1. Reproduce the 36 placements through $k=8$, including 16 eligible cases. Verify the two anchor words and both excluded controls. If historical object `153a4ee40218205bfbee8221e78ccc047bd9078d` is unavailable, implement the displayed coefficient test from fresh local expansions. Mark that as a separate calculation. Make the new replay self-contained.
2. For each center certify the first unequal coefficient pair, every earlier equality and the precise cutoff. Distinguish $x-a$ orders from orders in $y$. A cutoff through $s^L$ supports tests only through $j=\lfloor(L-1)/3\rfloor$. Preserve signs and cancellations.
3. Start with $h=1,2$ and $3\mid k$ in the derivative reduction. Aim at the full inequality. If it remains open, isolate the first uncontrolled coefficient and report a proven subfamily or an explicit finite range. At $k=9$ the old window needs degree 157464, above the 65535 limit of the existing driver. Check convolution safety or use a different certified window.
4. For each tested $k$, group eligible placements by $(c_0,c_1)$ and give a collision if present. Do not infer injectivity beyond the tested range.

## Coordinator review

Reserve `codex/vela-15-review` and `../witt-vela-15-review` for the next coordinator assignment. Own `research/chapter15/review/`, the chapter overview, shared indexes, claim statuses and replay links. Keep the existing preparation worktree intact. If the documentation has yet to land, reconcile it once during authorized integration.

* Review the integral proof separately from the Lean build. Replay the [baseline](baseline/check_reconstruction.py) from the documentation checkout and compare the $n=9$ difference in the designated subtraction order.
* Reconcile all three outputs for the same pair. Distinguish individual multiplicities, pairwise contacts and individual Cartier orders. A successful finite test never promotes the corresponding general statement by itself.
* Collect each base and head SHA, commands, dependencies, exact cutoffs, failed guesses, open assumptions and a clean status. Fetch again, inspect the diffs and run the affected checks before any authorized merge. Follow [AGENTS.md](../../AGENTS.md) for integration and publication. Return a decision on the next cycle with the unresolved cases linked.
