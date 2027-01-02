# How late can a failure be charged?

[Results](README.md) · [Forced signs and finite delay](Returns-35.md) · [Graph measurements](CHECKS.md)

The suffix-count idea in the independent research review is motivated by [Ochem, *Doubled patterns are 3-avoidable*, §2](https://www.lirmm.fr/~ochem/morphisms/motif45.pdf). The following cut argument supplies the missing step from counts to Hausdorff dimension for a precise **uniform** hypothesis. No bound on all arithmetic failures is assumed to have been established.

## The uniform charge theorem

Work in any prefix-closed ternary tree containing the root. A first failure at depth n is an excluded child of a surviving parent. Assign it to an ancestor j letters earlier, with 1 ≤ j ≤ n. Assume each surviving prefix at depth n−j receives at most a_j such charges of length j. The suffixes can depend on the prefix. Suppose 1 < λ ≤ 3 and

$$
\sum_{j\ge1} a_j λ^{1-j}\le 3-λ.
$$

**Then every cylinder cut covering the infinite paths costs at least one at exponent log₃ λ.** In particular the Hausdorff dimension is at least log₃ λ. This needs neither a return bound nor a stationarity assumption on the arithmetic.

Proof. Take a finite prefix-free cut of surviving nodes and let c_n count its words. If it includes the root we are done. Count surviving words that have not met the cut by X_n, with X₀=1. Then X_n is eventually zero by finite branching. Of the 3X_(n−1) children, every genuine failure still has its assigned ancestor in the uncut tree. Thus

$$
X_n=3X_{n-1}-\sum_{j=1}^n a_j X_{n-j}-c_n+s_n,\qquad s_n\ge0.
$$

Let H obey the homogeneous recurrence with H₀=1 and H negative indices zero. Induction gives H_n≥λH_(n−1), since H_(n−j)≤H_(n−1)λ^(1−j). Convolution or substitution gives X_n=H_n+Σ_{k=1}^n H_(n−k)(s_k−c_k). At a depth with X_n=0 divide by H_n to obtain 1≤Σ c_k λ^(−k). Compactness reduces open cylinder covers to finite ones. In the ternary ultrametric sets of positive diameter lie in cylinders of that diameter, and singletons can be covered at arbitrarily small cost. This proves the claim.

**Implication for 35.** Even if no absolutely safe prefix exists, finding a sequence of reachable starting cylinders with such budgets for λ tending to three would suffice. A different starting cylinder may be used for each λ. A single nonempty fixed budget does not reach λ=3.

## A version for sparse interruptions

Allow a bound a_(n,j) varying with the failure depth. Fix λ_n in (1,3], P₀=1 and P_n=λ₁⋯λ_n. Set b_(n,j)=a_(n,j)P_(n−j)/P_n. Assume

$$
\sum_j b_{n,j}\le 3/λ_n-1,\qquad
\sup_{i\ge1}\sum_{n>i}\sum_{j>n-i}b_{n,j}\le κ<1 .
$$

The second condition limits the total weight of charges passing across any earlier step. Then every cut satisfies Σ c_n/P_n≥1−κ and the dimension is at least liminf log₃(P_n)/n.

Indeed put y_n=X_n/P_n and t_n=max(0,y_(n−1)−y_n). Dividing the cut recurrence by P_n gives

$$
t_n\le c_n/P_n+\sum_j b_{n,j}\sum_{i=n-j+1}^{n-1}t_i .
$$

Sum to a depth where X_n vanishes. The left side is at least one, and the double sum is bounded by κ times that same left side. This proves the cut bound. For any smaller exponent the cylinder cost dominates a fixed positive multiple of 1/P_n.

For example, if at most one child of each parent is missing at square depths and no others are missing, take λ_n=2 at squares and 3 otherwise. Only j=1 is used, κ=0, and the dimension is one. The conclusion survives more general sparse events with controlled delayed charges. A raw count of rare rejections does not check either hypothesis.

## What the Atlas can measure

The earlier [mask test](Returns-35.md) asks when a discarded sibling finally loses every descendant along a fixed mask. The charge theorem instead bounds the number of first failures per ancestor, possibly many steps earlier. These are different measurements. For the latter, a natural experiment is to assign failed comparisons to the first interruption that exposes the responsible coefficient. Group by distance **and** earlier prefix, taking maxima before aggregating.

### Motif control

Build the automaton of proper prefixes of the forbidden words. Each digit keeps the longest suffix that is still a proper prefix, and completing a forbidden word kills the transition. [pressure.py](pressure.py) checks the following growth rates by integer vector inequalities. Controls sample new reflected pairs with the same number in each zero mask, using seed 35112. This compares only shifts avoiding listed motifs, with no arithmetic inference.

| Forbidden words | Length | States | Growth, original | Growth, matched control |
|---:|---:|---:|---:|---:|
|624|20|3,265|2.99999946311391|2.99999946311391|
|272|20|1,807|2.99999976597316|2.99999976597318|
|184|20|1,239|2.99999984168780|2.99999984168780|
|112|20|977|2.99999990363608|2.99999990363608|
|12,772|21|74,064|2.99999652127224|2.99999633936018|

Entries are lower endpoints to 14 decimals, each upper endpoint at most two last-place units higher. The 112-word motif model loses about 0.00000002924 in dimension, compared with about 0.00002688 for the corresponding pre-repair certificate. At length 21 overlaps have a measurable effect even after matching masks. One control provides a comparison, not a sampling distribution.

The original 624 calculation with λ=2.99999946 passes the charge inequality by integer comparison. Applying the same test to 112, λ=2.99999990 passes too. Neither list covers every first arithmetic failure. The graph itself already rejects some words at length 18. The cut inequality addresses the dimension step; finding the arithmetic charge assignment remains open.
