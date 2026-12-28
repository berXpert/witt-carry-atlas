# D5 · Higher graph quotients and their duals

Base `b760d5453bd9503b6c3511f47042190de7446653` on
`codex/lean-18-dual5`. [Graph5.lean](Graph5.lean) extends the
[D4 tail and tower](../formal4/README.md) over the ternary field.
All upper precisions are exclusive.

## The quotient in residual coordinates

For b ≥ 1 let Q(b,n) be the space of polynomials modulo powers
$r^{3^b}$ and terms of order at least n. The submodule `powers`
is defined by vanishing of coefficients below n outside multiples
of $3^b$. Theorem `description` proves precisely the asserted
description by powers. For b = 0 the quotient is zero.

The graph map sends (u,v) to the class of $v+u^3$. It is onto
by taking u = 0. Theorem `graphEq` identifies its fibers by
$$
v-t+(u-s)^3 \equiv r^{3^b} \pmod {X^n}
$$
for some r. Thus the negative graph relation and the additional
power relation are both present. The implementation uses residual
coordinates on the quotient and accepts polynomial representatives
for both entries. The root cut and its iteration appear explicitly
in the jet comparison below.

## Equivariance and tails

For every polynomial f divisible by X, substitution preserves the
denominator. Theorem `graphAction` compares substitution on both
entries with the linear action on Q. The maps `project` can decrease
the height b and the precision n simultaneously. They are onto,
commute with substitution and give a commuting square for lowering
one index at a time (`projectOnto`, `natural`, `square`).

For d ≤ n the tail is the kernel of Q(b,n) → Q(b,d).
Its substitution maps satisfy identity and composition in the
order f followed by g acting by f(g). Theorem `lowerAction`
intertwines them when lowering the height from b to c ≤ b.
Theorem `lowerOnto` proves surjectivity even on tails. If p
represents an element of the lower tail, subtract a $3^c$-th
power matching p below d. The result actually vanishes below d,
so works at the higher level too. At height one the quotient,
tail and action agree with Cohom20 and Tail4
(`first`, `firstTail`, `firstAction`).

## The comparison with D4

Theorem `jetRise` identifies the finite jet of a $3^b$-th power
with D4's iterated insertion of zeros. Theorem `annihilator`
proves that a polar pair reads equally on all equivalent polynomial
pairs exactly when it annihilates the two D4 relations on jets.
Equivalently it has the form (Cw,w), with C the one-step polar
Cartier map and w vanishing at all multiples of $3^b$ below n.
Theorems `representation` and `graphRead` show that every linear
reading on Q has such a unique w. Theorem `projectionDual` proves
that precomposition by `project` extends w by zero. Changing only
height leaves its coefficients unchanged.

This verifies linear actions and descent. It does not construct
a group of inverse parameters, classify invariant readings for
higher tails, or derive arithmetic orbit or depth tests.

## Replay

With Lean 4.30.0 and the pinned Mathlib, from the repository root run

```sh
(cd lean && lake build WittCarryAtlas.Binomial.Cohom20)
bash research/chapter18/duality/formal5/replay.sh
```

The script accepts an optional absolute path to a matching built
`lean/.lake`. It reads dependencies in place and compiles the
D2–D5 files in a fresh temporary directory.

The full replay passed. The 19 D5 audits and 27 inherited audits
reported only subsets of `propext`, `Classical.choice` and `Quot.sound`.
