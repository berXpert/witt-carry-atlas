# When does a failure cost a choice?

[Chapter 20](../../README.md) · [Arithmetic tree](../README.md) · [Checks](CHECKS.md) · [Roadmap](../../ROADMAP.md)

The address of 35 is 2201 in reading order. Its neighbor 58 reads 1102. Doubling 87 gives 174, which reads 01102. What did that extra zero change?

At place zero the first two orders after the significant digits of 174 are 10 and 18. Their ratio 9/5 becomes 729/5 after three zeros. The [zero-ray argument](Returns-35.md) explains why this particular deficit persists through arbitrarily many initial zeros. It also separates 23, 87 and 89 after multiplying by twice any power of three.

The next sign after 35 exposes a different question. At the [5/3 boundary](boundary/README.md) a competing term leaves three possible intercepts. At place zero, with three padding zeros, 22011 and 22012 give 111, 22021 gives 331/3 and 22022 gives 109. All three have the same slope 135. The derivation uses the coupled and ordinary-tail lemmas. The replay checks 48 finite readings.

## What the leading order leaves out

After four generations the normalized signed discrepancy follows the [same operator](../../../frobenius/profiles.md) as the centered-word profiles, up to an error whose order grows ninefold at each return. The exact algebra is

$$
(F+F^2)^2=F^2(1+F)^2,\qquad F(f)=f^3.
$$

The leading offsets give 972 and 486 at generations 12 and 13 for the original itinerary by [recurrence](Returns-35.md). The [Astra Lean review](signed-profile.md) extends the comparison to a 3-adic orbit. At generation seven the two normalized seed differences agree through the terms at 18 and 27. At 36 one has coefficient −1 and the other zero. The distinction persists indefinitely at the rescaled position, even when the two odd offsets agree. At degree 54 the coefficient cycles through three values.

For the larger [signed-return model](jets/README.md), the companion determinant can never recover after becoming zero. Each first sign 1 must delete the linear factor at −1 on a successful return. This keeps all 586 tested endpoints at nine pairs. Second derivatives at the three projective locations tighten the signed exponent interval to **(0.37298, 0.40526)**. This is a bound for a specified recurrence, not an entropy estimate for all genuine failures.

The [matrix comparison](address.md) uses the polynomial (1+P)² on a different operator. It explains exactly how the 24-dimensional doubling quotient loses its 13 negative-primary directions. The [product experiments](Masks-89.md) separately show why 87 can replace 89 in the 18-label obstruction.

## What matters for dimension

A sign choice can become impossible before arithmetic reports the failure. Along ordinary random masks, choose uniformly among the signs that still admit an infinite continuation. If forced choices have zero upper density on a positive-probability set, the [conditional cylinder estimate](Returns-35.md) gives dimension one. Infinitely many failures are compatible with this criterion.

The [cut argument](charges.md) gives another route. It converts uniform bounds on the number of failed completions per surviving ancestor into a Hausdorff bound. It also allows time-dependent costs if the delayed charges crossing each step stay under control. The five remaining masks in the previous graph do not establish such a budget.

The [backward mask calculation](delay.md) finds just two undecided masks at every length L ≥ 7 in five successive graphs. The [112-word repair](CHECKS.md) raises the conditional strict dimension lower bound to **0.99997312232**.

**Dimension one remains open.** The arithmetic bounds depend on local rooted-coordinate and continuation arguments. The calculations here are research evidence without new Lean theorems.

## How the investigation developed

1. [First failures](First-failures.md) recovered 352 of 624 universal omissions and proved the forced-label contradictions at 729.
2. [Masks and 89](Masks-89.md) recovered 88 more and proved the almost-sure recurrence condition for zero survivor mass.
3. [Returns of 35](Returns-35.md) recovered another 72, leaving 112. The direct two-place replay covers all 88 earlier words, all eight new five-sign words and two six-sign controls.
4. [Checks and latest graph](CHECKS.md) distinguish direct prefix comparisons, local return proofs and finite automaton bounds. The earlier notes retain the counts at their respective stages.
