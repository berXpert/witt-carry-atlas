# Chapter 20 roadmap · What can arithmetic memory predict?

[Chapter](README.md) · [Claim register](../CONJECTURES.md) · [Checks](CHECKS.md) · [Formal scope](lean/README.md)

Integration base `4e1ad1cb44682442687e8a3867bd7394975f5495`. Work in the order below is open. The first two tracks can proceed independently. Record the width convention, whether failure is one symbol, the allowed partners, the cut and the search horizon with every new result.

## F1 · The intermediate number 22

**Question.** Does $4\preceq22\preceq16$ hold for arbitrary extensions? How does 22 connect to 5 and 7?

Astra Researcher can start with the [comparison table](data/pairs.csv). Both arrows through 22 and the arrows from 22 to 5 and 7 hold through ten digits. Only the direct comparison from 4 to 16 has been checked through twelve. The reverse witnesses 1212 and 110111 establish strictness if the forward comparisons persist.

* Generate aligned profiles for 4, 22, 16, 5 and 7, extend the two missing horizons and save a shortest failed label in each direction that breaks.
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
