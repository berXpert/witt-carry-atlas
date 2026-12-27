# Chapter 18 roadmap

[Definitions and examples](README.md) · [Cycle 1 assignments](assignments.md) · [Claim register](../CONJECTURES.md)

Planning base on fetched origin/main is `31c7e7a334b62f37f3a178d9857427b886ffa640`.
This plan leaves [Chapter 17 cycle 7](../chapter17/ROADMAP.md) available
at its existing return point. The two investigations can proceed independently.

## Cycle 1 · Results

Common base `d57976e7d6c43fd19a648956a825760d91228f8c`.
[The chart](arcs/README.md) isolates the excess. Formal arcs have
no uniform bound even at fixed orders. [The return proof](returns/README.md)
confirms the scope of §3 for arbitrary unit pairs, including the
strict comparison $3h<D/2$ at each iteration. See the [comparison
table](README.md#predicted-and-observed-contact). This review does
not certify the earlier termination or general isolation arguments.

[Lean](formal/README.md) proves that monomial substitution cannot
increase $J/d$. The substituted seed and the first return already
differ in their excess at identical depths.

### Original questions

1. Derive the two monomial coordinates and the contact formula. Check
   that changing the Bézout solution preserves the measurement.
2. Compare parameter substitution, the repeated return block and the
   proposed intervening unit pairs. Which operations multiply $J$ and
   $d$ by the same factor? Distinguish equality of two orders from
   equality of arcs after substitution.
3. Establish the polynomial substitution law in Lean. Use it to state
   exactly what a search for increasing normalized contact must beat.

Meet at the seed and the two signed returns in the [brief](assignments.md).
Close the cycle with a comparison table of predicted and observed orders,
the scope of each proof, and the first failed step for any disputed row.
A counterexample or a documented precision gap is a valid review outcome.
Keep the variable-length family conditional until its uniform estimates
have been checked. Record accepted results in the register at integration.

## Cycle 2 · Results

Common base `92ef1aaefcf28d789741f2bdb8f623becc19fad2`.
The [scale-six witnesses](screen/README.md) refute the proposed
constant. The [family](entrance/README.md) attains $J/d=4/189$
infinitely often. [Lean](formal2/README.md) isolates precisely
the collision in the assumed windows. The [fixed-order review](spectra/termination.md)
gives a finite representative bound that depends on the orders.

### Original questions

**Where can improvement enter?** The reviewed family has
$63J/d=1/(2\cdot2^m)$ for matching signs. Adding more unit pairs
cannot produce an improvement. Prioritize the double-zero entrance
at scales divisible by three, where the previous argument stops.

Start from the reviewed $8/7$ cases. Test the concrete candidate
$63J\le d$ separately for each sign. This candidate is a search target.
A violation eliminates this constant alone.

- Revisit the [archived spectra](../arithmetic/astra/normalized-excess/checks.txt)
  at $(63,72),(126,144),(189,216)$. Audit reachability and precision
  before claiming all-length coverage. Review the fixed-pair termination
  argument separately from those finite graphs.
- Examine the double-zero entrance in §3 of the earlier study. Preserve
  its safety, ending and $3\nmid s$ hypotheses. Investigate $3\mid s$
  and other entrances separately. Predict a bound before extending a scan.
- For any improvement save a shortest known witness, the exact leading
  residual and the preceding digit transitions. Ask whether it can
  return to the same slope with a strictly larger ratio repeatedly.

Proceed to a global bound only with an argument covering all entrances
and returns. Otherwise publish the restricted result and identify the
missing class. A bounded list of scales cannot settle a fixed ray.

## Resume here · Cycle 3

**Can $189J>4d$ occur at $8/7$?** This is a search target arising
from the doubling family. The finite maximum alone gives no upper
bound. Freeze a prediction before increasing the search range.

1. At $s=3k$, condition on the [collision](formal2/README.md).
   Determine which next coefficient makes $J=4k$ and what could
   cancel it. Separate the cases $3\mid k$ and $3\nmid k$.
2. Compare the length-twelve controls at $(378,432)$ with $J=6$
   and $J=8$. Track the entering tie, then test entrances outside
   the doubling construction. Keep signs and precision explicit.
3. A shortest word need not have the smallest depth. To establish a
   depth minimum, cover every smaller feasible pair at arbitrary
   lengths, including any multiplier not excluded by a proved rule.

### Which measurements predict the next contact?

Choose a transition still unresolved in cycle 2. Compare arcs having
the same slope, signs and normalized contact. Test whether the first
nonzero coefficient of $Y-\lambda$ separates different outcomes, then
increase precision only as required. Record a separating example or
prove a sufficient window with explicit hypotheses. Compare the method
with [Chapter 15](../chapter15/README.md), where contact concerns two
words rather than one arc and a prescribed curve.

For an unboundedness claim require a family on one fixed ray and sign
with a proved divergent lower bound on $J/d$. For boundedness require
a uniform estimate independent of length and scale. Mark any dependence
on earlier unreviewed arguments explicitly.
