# Beyond the 48 — typical edits and the geometry of 35

Chapter 20 exploratory research. The graph statements and integer estimates can be checked independently. The dimension bound for the strict set uses the earlier local and return lemmas, including the six-pair rooted formulas and their error budgets. This is a proposed computer-assisted argument. It has not received an independent two-place replay of the 48 or Lean verification.

## 1. Recovering the 48

Use the twelve starts abc00 (a,c nonzero), with the next sign oriented to 1. The remaining two fourteen-sign tails are 12221121122121 and 12222121122121. Reversal of all signs gives the other orientation. In the old calculation the last deep pairs were allowed unrelated remainders at precisely the weight tested by the final cancellation. Two pieces of information suffice in the new calculation.

### The deeper pairs

Write B for the first coordinate after abc00, of order b, and X,J for the first two after abc001. Use U_i,V_i as in Hierarchy-35. At stop three the rooted even and odd orders are at least b and 2b, respectively. checkprefix.py checks the bounds through all slots needed, using Witt homogeneity and the measured first orders. For the first zero, the new first order stays b and all positive even roots have order at least 2b, odd roots at least 3b. At the second zero the positive even roots have order at least 3b, positive odd roots at least 6b. The unrooted second slot at stop five has order at least 5b by J'=K−XJ(X+J) since K at stop four costs at least 6b.

At the next sign X=−B²+O(order 5b). In the perfect closure take z³ to be the square root of −X with leading term B. Thus z³=B+O(order 4b). Count one weight per b/3. At positive even slots the shifted contribution has rooted order ≥6b. At positive odd slots it has order ≥9b. For the even carry the preceding odd slot has scalar order ≥4b and shifted order ≥9b, before the common cubic rooting adjustment. A mixed cubic costs at least (2·4+9)b/3. Earlier even inputs already cost ≥6b when transported to that slot. For the positive odd carry the preceding even inputs cost at least 2b and 5b, giving mixed cost ≥9b, and earlier inputs cost ≥12b. These comparisons use the divided-ghost addition formula, or equivalently the weighted Witt addition polynomials. At the first odd slot the carry also costs at least 9b.

Consequently through the precisions below the positive slots are determined by the sign scalar. scalar6.cpp expands its coordinates to degree 5999. After rooting, the first positive even scalar starts at −B²+B^(10/3)+B^(11/3)+B⁴. The even scalars at i=2,…,6 also contain B³. The positive odd scalars through weight 18 are B⁴+B⁵, as is J through that precision. Thus use

    U₁ = −z⁶+z¹⁰+z¹¹+z¹² + error(13)
    U₂,…,U₆ = −z⁶+z⁹+z¹⁰+z¹¹ + error(12)
    V₁,…,V₆ = J + error(19).

The error arguments are inclusive lower bounds. This strengthens the previous truncation even for the start 121001 where membership in the earlier refined subclass was unavailable. The needed slot formulas and exact first pair correction remain assumptions of the arithmetic bridge.

### The first-pair coefficient

Put E=J−X². With the chosen sign of z its first term is z¹⁵. Determine k in F₃ by testing (E−kX⁴)²+X⁵. This product has one factor of weight 15 and the remaining factor is the correction after z¹⁵+kz²⁴. The leading tests in norm.py use independent initial slots, computing integral Witt addition before coefficient reduction. In units of z the next weights found are

|k|Oriented six-digit starts|Next weight|
|---|---|---|
|1|111001, 112001, 221001, 222001|26.5|
|2|101001, 201001, 211001, 212001|27.75, 27, 25.5, 25 respectively|
|0|102001, 122001, 202001|27, 25.5, 27 respectively|
|0|121001|25|

Only 121001 needs a further reading. For this start the coefficient at 25 is +1. To check it without extracting fractional powers, cube the preceding product after subtracting 2E B^(25/3). The leading weight in the original sixfold units is 1452 with unique monomial 2t^242. Replacing B^(25/3) by z²⁵ or including the quadratic correction cannot affect this precision. Since the scale divisor is 12, the remaining correction has weight 1452/(3·12)−15=76/3. See resolve2.py. The first series alone determines the leading term.

full48.py propagates both tails at each of the four sufficient precisions. A general remainder is used unless the exact order 76/3 is needed. Both tails give the same excess over 5d/2 at d=4374.

|Condition|Excess|Number including reversals|
|---|---:|---:|
|k nonzero|729|32|
|k zero and next weight ≥25.5|732|12|
|121001|733|4|

In the third case the surviving term is a cube of the distinguished marker. All excesses are strictly below 875 and d/5. The label agrees with the final sign. The earlier prefixes pass in the original graph. As in the previous construction we insert the early destination at the penultimate prefix only from the tall entrance. The result depends on the sufficient local arithmetic guards. No assertion that a missing graph edge is a real arithmetic failure is used.

## 2. The hierarchy

beyond.py constructs 630226 reachable subsets. Every subset can return to one containing the start within four digits. The minimized graph has 11289 live states. Integer row comparisons give growth between 2.99991137555828 and 2.99991137555829 and the conditional bound dim_H S₃₅ > 0.99997310978. The increase from the earlier bound is small because forbidding a word in all contexts and rejecting it only at the entrance have different effects on growth.

|Length|Missed from entrance|Missed from every state|
|---:|---:|---:|
|18|736|0|
|19|7632|0|
|20|71644|1936|

hier.py enumerates entrance omissions, then propagates the whole live-state set on their shared prefixes. All shorter words extend to words of length 18. The new universal set has 25 zero masks and 704 members with 14 trailing signs. Repetition gives a worst-case lower bound of floor(n/20) edits. The previous two certificates had 192 and 48 universal words at length 19.

## 3. Entropy of difficult histories

Let d_n(w) be minimum Hamming distance to an accepted length-n word from the entrance. Use uniform independent ternary input. For s>1 choose an integer positive vector v and put

    T_s(v)_i = (1/3) Σ_x min_{y allowed} s^[x≠y] v_{next(i,y)}.

The choice is made after seeing the current digit. If T_s(v)≤αv then induction, using the indicated policy, gives E s^d_n ≤ α^n v₀/min(v). Thus the upper base-three counting exponent of d_n≥δn is at most 1+log₃α−δ log₃s. The same bound applies to Hausdorff dimension of the limsup of the corresponding cylinders. It uses only a cylinder cover and convergence of a geometric series. This is an upper bound, not an assertion of exact entropy. Floating iteration only proposes v. tailbound.py checks the integer inequalities, bounded machine intermediates and rational log comparisons.

At s=5/2 the upper ratio is 1501614691807/1501524295053. At δ=1/10000 the difficult exponent is below 0.9999714. At s=1001/1000 the ratio is 1000019103367/1000019069674. Summing the tail probabilities gives almost surely limsup d_n/n ≤0.00003371. Conversely a radius-δn ternary ball has exponential cost at most h(δ)+δ ln 2, with h binary entropy in nats. For δ=0.0000019 this plus the upper graph log growth is strictly below ln 3. A union bound followed by summability gives almost surely liminf d_n/n ≥0.0000019. Both statements concern this fixed graph.

### Why typical edits suffice

Consider any sequence of nonempty certified length-n block sets L_n at a common entrance, along an unbounded subsequence. Write r_n for mean fractional distance under uniform input and h_n=ln 3−ln|L_n|/n. The following elementary sandwich makes the target precise.

    r_n ≤ sqrt(h_n/2)
    h_n ≤ h(r_n)+r_n ln 2.

For the first inequality draw a uniform accepted output sequentially. Couple each conditional next digit maximally to a fresh uniform ternary input, keeping the input conditional law uniform given the entire joint past. The mismatch probability equals total variation. Apply Pinsker in nats, then Jensen and the relative entropy chain rule. The resulting input is iid and optimal distance can only be smaller. For the other inequality map each uniform input to a nearest accepted word. The output entropy is at most ln|L_n|. Recording the coordinate errors given the output costs at most n times binary entropy of their mean plus nr_n ln 2, by concavity and two alternatives per mismatch.

Thus vanishing typical fractional edits and full exponential block growth are equivalent. With uniform o(n) return costs to the common entrance, grouping by return length and concatenating proves dimension one. Equivalently it suffices that for every fixed positive threshold the fraction exceeding it tends to zero along the same sequence. A vanishing mean would also force shortest universal obstruction lengths to diverge, since any fixed universally excluded word occurs in random disjoint blocks at positive frequency. The converse does not follow. No vanishing-mean sequence has been proved here.

## 4. The eleven-step game

For the refined graph, V_n is the vector of finite-horizon costs against an adaptive adversary when one digit is seen before choosing the output. The update at each state is the minimum of the worst unedited continuation and one plus the cheapest continuation, treating disallowed continuations as infinite. The equality V₇₀=V₅₉+1 holds in every component, giving rate 1/11 by additive homogeneity. cyc.py finds an optimal eleven-step loop through state zero for the corresponding rotating horizon phases. Input 22220220000 becomes 02220220000. The four terminal zeros return to the entrance. This is an optimal tie choice in a finite-horizon game. The unedited string also returns to zero, so repetition of this input does not force one change offline. There is no established identification with the arithmetic deficit eleven.

## 5. Inheritance

For all 80 positive numbers use the minimal low-first ternary address plus three zeros. count80.py applies the sufficient zero-ray guards of Zero-rays-35 with starting h=5 or 6, retaining only successful tests. The proof uses the same alternating-ratio bounds and b≤q/10. At zero 58 pass, at one 52. The possible formulas are C(m)=p·3^m−q−12m. In particular exactly 31,35,58,62 among the passing first-place addresses have (p,q)=(729/5,24). All four also have (162,24) at one.

For unordered nontrivial factors with product at most 80 and all three addresses passing at the given place, the product matches a factor in 40 of 48 tests at zero and 22 of 31 at one. These are conditional counts within a selected set. Both 5² and 5·7 fail to match at zero and match at one. For 7² the direction reverses. This rules out universal inheritance in these deficit measurements. A failed guard itself supplies no counterexample.

## Replay

Run bash replay48.sh after extracting. Python and NumPy are required. DEEP=1 regenerates the lengthy symbolic tail checks and the graph. LOCAL=1 uses C++17 and GMP for the scalar and entry tables. Earlier archives supply data and notes. The default replay compares the symbolic prefix outputs, rechecks the two-place guards, entropy inequalities, game cycle and the universal census.
