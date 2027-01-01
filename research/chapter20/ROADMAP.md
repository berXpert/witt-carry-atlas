# Chapter 20 roadmap · What can arithmetic memory predict?

## Next investigations · F5–F9

Resume from [the tree inside 35](tree/README.md) and [checks](tree/CHECKS.md), integrated from base `2131bbe633af15925602d6932e2a8b29bc2cec40`. Keep F1–F4 as the original questions. Record failed tests as well as improvements.

1. **F5 · Fixed points.** Classify $-a/(3^m-1)$ by reduced denominator. Compare seeds with the same denominator against the order through 4, 22 and 16. Test whether the 16 in $-7/16$ predicts any inclusion after controlling for cancellation. No such connection has been proved.
2. **F6 · Multiplication on digits.** Give an explicit input convention for two encoded addresses and produce the product modulo $3^m$. Measure states across the cut between operands. Separate fixed suffixes, a transducer and direct series substitution. Formalize the Cayley-series hypotheses.
3. **F7 · Zero.** Test every nonzero address at widths three and five for bounded repetition precision. The parity law concerns one special stop. Prove or refute uniqueness of zero at every width before generalizing the base.
4. **F8 · Memory at 27, 54 and 81.** Normalize the difference of the two observables after its first disagreement. Can a digit block realize the resulting leading unit? Predict the next coefficient at both places before computing it.
5. **F9 · Conditional sign entropy.** For each zero mask count extendible sign assignments, including partially successful masks. Seek a repeatable family with sublinear loss or a strict upper bound. For 737 test lengths 14 then 15 and retain a shortest counterexample if one appears. Exclusion of (73,64) is already settled.

## Original program

[Chapter](README.md) · [Claim register](../CONJECTURES.md) · [Checks](CHECKS.md) · [Formal scope](lean/README.md)

Integration base `4e1ad1cb44682442687e8a3867bd7394975f5495`. Work in the order below is open. The first two tracks can proceed independently. Record the width convention, whether failure is one symbol, the allowed partners, the cut and the search horizon with every new result.

## F1 · The intermediate number 22

**Question.** Does $4\preceq22\preceq16$ hold for arbitrary extensions? How does 22 connect to 5 and 7?

Astra Researcher can start with the [comparison table](data/pairs.csv). The [depth-eleven replay](tree/CHECKS.md) checks both arrows through 22 and the arrows from 22 to 5 and 7. The direct comparison from 4 to 16 holds through twelve. The reverse witnesses 1212 and 110111 establish strictness if the forward comparisons persist.

* Generate aligned profiles for 4, 22, 16, 5 and 7, extend the two missing horizons to twelve and save a shortest failed label in each direction that breaks.
* Derive the residual bounds for 22 at 0 and 1. Test the one-zero reset of the [review](review.md). Separate agreement on the reset language from all-word inclusion.
* Lean target F1a is an abstract invariant for the reset blocks. F1b needs the local Witt hypotheses and a simulation relation that includes stops following failures.

## F2 · The interaction rank theorem

**Question.** When does the positive-factor pass matrix have full rank?

The width-four ordinary matrix on factors 1 through 80 has ternary rank 80 for digit 1. The full modular matrix has rank 57. These are separate experiments.

* Fix the ordinary minimum-width convention first. For base p, index by 1 through $p^n-1$, retain all higher product digits, append 1 and compute rank over the same field. State the places used in each field, especially the coincidence of 1 and −1 in binary.
* Start with small ternary widths and then binary and base five. Publish a nonzero minor or null vector, a pass definition and a separate modular control. A single singular example refutes the universal version.
* Lean target F2a is a finite rank certificate. F2b connects the one-step profile recurrence to the two signature tables.

## F3 · Minimum supplementary memory

**Question.** Given a future class, which arithmetic data distinguish the inputs needed by multiplication?

A class of size c needs c distinct supplementary labels for arbitrary partners. At depth ten the maximum is seven, so a local enumeration needs two trits. The remaining problem is to construct the labels from arithmetic, or economically measure them.

* Compare digit functions, local residual coefficients and extra partner tests on the size-seven and size-six classes. Freeze the formulas before extending the horizon.
* Distinguish one shared map from a class-dependent map and adaptive readings from fixed lists. Require a collision for each proposed cheaper design. Include the class of 5 and 7.
* Lean target F3a is the relative lower bound with the class given. F3b verifies a concrete arithmetic encoder and its decoder.

## F4 · The hierarchy of fractal memory

**Question.** How can one find the next necessary historical distinction systematically?

The old optimistic strict ceiling 0.97605649 is below the refined strict lower bound 0.97676810. The old ceiling bounds a proof method. It cannot rule out dimension one for the actual tree.

* Group histories that enter the same graph state and disagree at a later stop. Minimize the separating suffix, then derive a local coefficient that detects the difference.
* Require a return rule, a disjoint test on deeper profiles, and rational upper and lower comparisons for the revised graph. Retain the strict and checkpoint variants separately.
* Lean target F4a verifies the scalar jets through degree 13. F4b formalizes weighted carry bounds. F4c checks the graph inequalities and the path-to-Witt implication separately.

## Handoff

Vela maintains the shared indexes and records which claims change. Astra Researcher can supply replayable tables and shortest counterexamples. Astra Lean can promote checked implications incrementally. No later cycle should assume that the finite order has stabilized, that all squares inherit their factors, or that an unresolved graph edge is a failed arithmetic stop.
