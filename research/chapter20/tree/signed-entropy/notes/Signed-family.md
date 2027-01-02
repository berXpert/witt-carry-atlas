# The signed family, two boundaries and waiting times

Chapter 20 research note. Addresses are low digit first. Work over characteristic three. The signed family argument uses the all-index low scalar formulas and rooted pair lemma of the Atlas (PR 53 arithmetic and the notation of Hierarchy-35 and Return-729). The dimension result also assumes the earlier local guards, tall entrance, sign reflection, intermediate strict readings and graph interpretation. This is an exploratory proof conditional on those inputs. There is no Lean verification or direct two-place replay of the new graph.

## 1. A leading-term theorem at every scale

For the formal residual [x] write D(w)=(J−X²)²+X⁵ where X,J are the first two coordinates after w001. There are sign words w_n of length 2n+2 with

    in D(w_n) = (−1)^(n+1) x^(53·3^n).

Use w_0=11 and w_1=1222. For n≥2 start with 11222 if n mod 4 is 2 or 3, otherwise 122111222. Append floor((n−2)/4) copies of 11221122. Finish with 1 for even n or 222 for odd n. These words need not nest.

Here is the induction. At an odd stop of length 2j+1 use t=x^(3^j), U_i and V_i the 3^i-th roots of slots 2i and 2i+1. With X=U_0 leading as −t², define

    U_i = X + C_i t³ + o(t³),
    V_i = b U_i² + d_i t⁵ + o(t⁵).

At the first digit 1 the initial b is 1 and C=(0,0,1,…), d=(1,1,0,…), constant from index two by the low scalar expansions. For a pair a,c put h=b−a. Use only h=0 or a=c. If h=0 require d_0 nonzero to cover the intermediate tie. With t replaced by t³ the new label is h and

    C'_i = C_(i+1)−C_1,
    d'_i = d_(i+1)+a C_(i+1)−h² c d_0.

Indeed with H=V_0−aX² the pair lemma gives U'_i=U_(i+1)³+M through order 9 and V'_i=V_(i+1)³−aX⁶ through order 15, where M=aX⁴+X⁵−cH². The order-8 term in M disappears when h is nonzero. When h=0 it is common to all U'_i and the subtraction h(U'_i)² vanishes. Expanding the difference gives precisely the displayed d' formula. This calculation keeps common lower terms inside X.

Both starts reach b=1,C=0,d=1 everywhere. On uniform states the pair 11 takes b=1 to 0 preserving d. The pair 22 takes b=0 to 1 and reverses d. Thus 11221122 restores the state. From b=1 the pair 22 takes b to 2 and reverses d. The last digit always equals the current b. At this tie the first series has leading term (−1)^n t⁵. Slot 3 leads as −t¹⁸ from U_2^9. The sign scalar in slot 3 costs at least 24 and carries cost more than 18. Slots 1,2,4 have respective lower bounds 6,12,36 by the shift and carry bounds. Through the next two zeros the first term survives and slot 3 moves to slot 1. In the second zero the slot-one carry costs at least 22 from the previous slot-one bound 12 and first order 5. The series in slot 2 after both zeros has order at least 36. Therefore the B⁷Y calculation of Return-729 applies with B leading as (−1)^n t⁵ and Y as −t¹⁸, proving the formula. Swapping 1 and 2 in w_n before appending 001 gives the opposite sign by the formal reflection r↦−r(−x). The exponents 5·3^n are odd and 18·3^n are even.

familyproof.py checks the first 100 state itineraries. compare.cpp performs independent formal integral ghost replay for n=0,…,4. In the four comparisons D(w_n)+D(w_(n−1))³ first differs from zero at 161,479,1433,4305. Thus the leading-term conclusion cannot be upgraded to a full-series identity. The common slot ratio 18/5 supplies marker excess 9/5 for these starts. Its 81-fold amplification gives 729/5 when the separate suffix guard applies. A uniform suffix proof for all these starts is not asserted.

## 2. The four exceptional histories

Use Return-729 normalization with d=13122 and H=J−bX² just before the last tied sign. The input after 01001 has coefficient k=2 at weight 24, versus k=0 after 02001. Holding the other symbolic bounds fixed, switch.py tests k=0,1,2 for both tails with marker weights 51/2 and 27. At excess 2187 the coefficient is −k in every test. For zero k the unique reference term is +1 at 2190. Marker weight 27 is a control. Hence the difference of three is explained by removal of a single lower term. The four actual words at 8/3 have nonzero H. Use the tied sign and either next sign c to get a T state of label zero, then 00 to the contact state. This bypasses the early guard at 8/3.

## 3. A repeatable continuation for the 192

At the 5/2 boundary the first discrepancy is a nonzero term at 32805. Take t=z^6561 in the previous normalization. The odd stop before the tie has X leading as −t². All positive U_i agree with X through t³, and V_i with J through t⁵. To see the uniformity, before the seven pairs all positive U_i from i=2 agree through weight 9 and all positive V_i agree with J through 15 by the low sign scalar and the two-zero floors. One pair shifts input indices by one and cubes differences to the current precision. The added terms are common through weights 9 and 15 in local t units, including at index zero since the extra X⁹ costs 18. Inductively the last comparisons use indices ≥7 at the beginning. half.py also checks the first two positive output comparisons directly with the finite scalar patterns. Only the low uniform orders are needed for arbitrarily deep inputs.

Thus C=0 and d_i is constant nonzero in the induction of §1 (here d_i is a coefficient). At the tie use either following sign. The new b is zero and d is preserved. From b=0 use 22 to b=1, reversing d, then 11 or 12 back to b=0, preserving d. This can repeat indefinitely, producing two choices every four digits, dimension log(2)/(4 log(3)) within this restricted continuation. At either state 00 reaches contact by the earlier T return lemma since b=0 or the discrepancy is known. The graph uses both choices without identifying the entire arithmetic residuals.

The raw graph has 639528 reachable subsets. Every subset has a path of length at most five to a subset containing the entrance. The previous bound of four no longer covers this construction. The minimized graph has 11672 live states. Growth is in [2.99991140936644,2.99991140936645), giving the conditional lower bound >0.99997312004. Universal omissions at length 20 fall from 1012 to 816. verify196.py checks the exact set difference. The 816 are certificate gaps, not established failures.

## 4. Multiplication in the 243-address sample

Use the same unordered factor-signature problem as Return-729. Positive minimal ternary addresses are padded with 000. Prefixes for the new five-digit numbers use precision 500 and full measurements use 9000. Rows reaching the cutoff in a required order are excluded. Older measurements retain their original cutoff. The two sufficient test samples contain 182 and 164 addresses and respectively 207 and 121 qualifying products with factors ≥2 and product ≤242. Each input is the old two-parameter sequence class plus one individually assigned supplementary label. The target is the product's two-parameter class.

minlabels.cpp backtracks over factor labels, keeping a partial symmetric product table. For each class one may introduce just the next unused label since the label names are interchangeable within a class. The search tries all assignments up to this symmetry, pruning conflicts and choosing a constrained factor first. Failure for 8 labels at zero and 6 at one rules out smaller alphabets by inclusion. Assignments in labs0 and labs1 are checked separately against every pair. Minimum alphabet sizes are 9 and 7. These results are sample-specific and permit different tables at each place. They do not establish an asymptotic law or an intrinsic digit formula.

## 5. How long must arithmetic wait?

Let L_(j,n) be the surviving prefixes in certificate j. Use a common bound R on return lengths with zero padding at the entrance. Define p_(j,n)=|L_(j,n)|/3^n and T_j as the one-based first rejection. Return-729 showed that unbounded mean waiting time suffices. More generally let

    F_j(s) = Σ_(n≥0) s^n p_(j,n).

For s>1 this is E[(s^T_j−1)/(s−1)] in the extended sense. If the dimension D is below one, closing blocks gives |L_(j,n)|≤3^((n+R)D), hence

    sup_j F_j(s) ≤ 3^(RD)/(1−s·3^(D−1))  for 1<s<3^(1−D).

Consequently it suffices to prove unbounded F_j(s) across certificates for each s>1 arbitrarily close to one. Ordinary means may even stay bounded. For example a uniform lower bound c exp(−√n) at arbitrarily large single horizons would force this divergence although the model tail itself is summable. In terms of first-rejection hazards, writing p_n as the product of conditional continuation probabilities gives the equivalent sublinear cumulative logarithmic loss along such horizons.

For a finite reachable graph of growth λ the threshold for F is 3/λ by the radius of the nonnegative path series. For this graph it lies between 1.00002953108324 and 1.00002953108325. Mean first rejection increases from 33884.93402 to 33885.10593 digits by the integer residual check in delay.py. No fixed graph here proves unbounded waits. The signed construction supplies a repeatable subset, but its branching alone falls far short of the necessary entropy. The approach needs control over much larger families of histories.

## Reproduction

Run bash replay196.sh with Python, NumPy, C++17 and GMP. DEEP=1 also recomputes the boundary probes, graph and five-digit tables. The earlier input bundle is included. The default checks saved graph growth, labels, waits, finite signed itineraries and independent formal series.
