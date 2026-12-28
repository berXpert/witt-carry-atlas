# Cycle 27 · the residual on ternary jets

Base `536c036e222338e3afb6a20a9cffad9ac38b3f85` on
`codex/lean-18-lift27`. [Lift27.lean](../../../lean/WittCarryAtlas/Binomial/Lift27.lean)
proves the linear residual calculation in [Paper II §2](../synthetic2/README.md#2-the-difference-between-transports).
For every n > 0, V(n) retains coefficients 0 through n−1. Its elements
are polynomial classes modulo Xⁿ over F₃, including cube positions.

## Exactness and inversion

In offset coordinates, subtract the formal difference −uD from the
linked difference −D³ to obtain Rᵤ(D) = uD − D³. This defines a linear
map because cubing is additive and fixes ternary scalars.

For u nonzero, `kernel` says every kernel element is a constant a with
(u−1)a = 0. Theorem `image` says a requested output p occurs exactly
when its constant term equals (u−1)a for some a. The constructive step
in `solve` starts with that a. Given the current error e, adding ue
to the input replaces e by (ue)³. Every positive error order therefore
triples until the error is outside the window.

For u = −1, `negative` proves bijectivity. For u = 1, `exact_one`
proves the exact sequence

    0 → F₃ → V(n) —R₁→ V(n) —constant coefficient→ F₃ → 0.

The left inclusion takes a to the constant jet. This includes n = 1,
where R₁ vanishes. The projection from n to m is surjective for m ≤ n.
Theorems `forget` and `endpoints` prove commutation with Rᵤ, inclusion
and constant reading at every positive lower precision.

## Substitution

For a polynomial f of order one with linear coefficient ε,
`action` sends D to ε D(f). This commutes with the residual and
with forgetting. Both end terms carry multiplication by ε
(`natural`, `action_cut`, `action_ends`).

Theorem `offset` derives the sign from shifting by any odd multiple
of 81 when n ≤ 81. Indeed f/X has constant ε, and taking its 81st
power delays any further contributions by at least 81 places.
This covers both 405 and 1215 for the paper's n ≤ 27. The abstract
residual calculation and its signed commutation law have no upper
bound on n.

These results concern polynomial classes. They do not certify
that a given difference occurs between two histories, or that the
two histories satisfy the observation constraints.

## Replay from the repository root

```sh
cd lean
lake build WittCarryAtlas.Binomial.Lift27
lake env lean ../research/chapter18/formal27/Audit.lean
```

The targeted build passed. All 30 audited declarations used only
propext, Classical.choice and Quot.sound.
