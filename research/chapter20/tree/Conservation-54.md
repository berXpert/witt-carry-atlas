# Why the excess is 54

Research. These are mathematical arguments with small exact computer-assisted steps, not Lean proofs. The replay contains the earlier local lemmas used here. Digits are read in extension order, with 2 denoting the negative sign. D and E are the two local orders. The strict tree of the four-digit seed 35 requires D/10=E/8 at every stop.

## 1. A conservation theorem

Let C=2211, U=21111211, H_n=1 C^n U. Let W be either 12221112 or 12222112. Start at the formal Witt residual [x], at 35 after 000, or at the intermediate word 22000. Write g for the initial local order, respectively 1, (10,8), or (5,4). For n≥1 the first-coordinate order after H_n 00 W is

    g (23571 · 9^n + 54).

The formula is for the specific entries above. The 22000 case starts before the final 1 of 251. At n=0 the formal multiplier is 23571 without the correction. At 35 the opening 000 is safe. The strict comparison along the sign part follows from the pair rule in Witt-primes. Each C has nontied first stops. The successive sign states before the four pairs of U are 1,−1,1,0. The sole tie at the third pair sees a nonzero second polynomial −z−z². Odd pair endpoints triple the order in every case. The two zeros preserve it. The earlier W prefix calculation from Zero-and-89 gives 2,4,6,15,18,36,54 in units of the order just before W. In particular the final equality for 35 is reached through successful stops.

### The small excess before the observation

Normalize all orders by g. At an odd sign boundary let A,B be residual coordinates zero and one, β the leading sign state, d=ord A, T=B−βA². After 1 C^n one has β=1 and d=2·9^n. The finite ghost calculation at n=2 gives d=162 and ord T=407 in all five local inputs. Thus ord T=5d/2+2.

The spread bounds from Conservation §2 hold from five signs onward. In rooted slots the differences from A and B have orders at least 5d/3 and 8d/3. The first-sign proof there applies since the shifted odd orders exceed 10/3 and the shifted positive even orders are at least 6 in initial units. The inputs here meet the earlier high-contact bounds. In particular all three entries satisfy the hypotheses of the conservation step for a pair a=c=−β. It triples d, flips β and preserves any positive excess δ<d/2 above 5d/2. For clarity, the leading surviving term in T' is a A₁³ A² T, where A₁ is the next rooted even slot. Its order is 15d/2+δ. The competing cubed error starts at min(15d/2+3δ,8d). Both pairs of C have this form. This proves ord T=5d/2+2 for every n≥2, including for the actual 35 input.

### Why 27 multiplies the two

For any pair a,c the local formulas of Conservation, after replacing the next rooted slots by A,B using the spread bounds, are

    A' = A³ + a A⁴ − c(B−aA²)² + O(5d)
    B' = B³ − a A⁶ + O(8d).

Here O is a lower bound on vanishing order. Iterate the polynomial part on the four pairs 21,11,12,11 starting at A=x, B=x²+t. Give x weight 1 and t weight 5/2. Write P,Q for the outputs. The state ends at β=−1. The following exact calculation is in F₃[x,t] through weight 1215/2. It is reproduced by pair.py and verify54.py.

    (Q+P²)³ + P⁷  ≡  t²⁴³ − x⁵⁴⁰ t²⁷
                     = (t⁹ − x²⁰t)²⁷.

Precision check. In the rest of this paragraph use the original d before U as unit. At a pair input of first weight r the two slots have weights at least r,2r. Keep through weights 1.5r and 2.5r. Discarded terms are at least another half unit higher, including the pair errors at the first update. If errors are ≥1.5r+0.5 and ≥2.5r+0.5, cubing triples their orders. In the fourth power and squared difference the errors start at ≥4.5r+0.5. In the sixth power they start at ≥7.5r+1.5 by cubing a square. The new pair errors at weights 5r,8r also suffice. Thus the same margins hold with r replaced by 3r. Finally Q+P² has weight at least 2r and its error at least 2.5r+0.5. After cubing, or taking the seventh power of P, the final error starts at 7.5·81+0.5=608. This justifies the finite truncation even when lower terms cancel.

Now substitute x=A,t=T. The two displayed monomials have orders

    (1215/2)d + 486     and     (1215/2)d + 54.

The remainder has order ≥608d. Since d≥162, the second monomial wins strictly. The absolute excess is therefore 27·2. This 27 is the third Frobenius power in the readout. A numerical match to the spacing of the 81-point companions does not establish a map between the two constructions.

After U the first order is D*=81d. The two-zero W expansion from Invisible-histories §1 is X^138 times the contact just computed plus terms of order ≥146D*, where X is the first coordinate after U. Its hypotheses hold since the contact order is strictly above 7D*, which forces ord(Q+P²)=7D*/3 for the actual slots. Thus the answer is 145.5D*+54. At n=1 a separate ghost extraction gives D*=1458 and contact order 10989=7.5·1458+54 on all five inputs. The same W expansion closes that base case.

## 2. Reading past the conserved term

For n≥3, d≥1458 and even 486 is less than d/2. In the contact polynomial, subtract the entire leading expression −A⁵⁴⁰ T²⁷ using the actual incoming series. The remainder has order (1215/2)d+486. This is a corrected observable. It does not assert a second raw coefficient at a specified gap because the subtracted monomial itself is a series. The exponents 27 and 243 factor the observed excesses as 2·3³ and 2·3⁵.

A separate finite example shows how little may be needed to distinguish two histories further. For the formal input with parameter x, compare 121121112 and 121121212. They differ by replacing one sign. Both have β=−1, polynomial column (1,−z), zero boundary vectors, and the same contact order 1216. Both have W order 23572. The contact (J+X²)³+X⁷ has coefficients starting at x^1216 of (2,2,2,0) and (2,2,1,0) respectively. Thus even the first two nonzero coefficients agree. This is a parameter-dependent series distinction. An ordinary digit suffix reading this particular difference as unequal first orders has not been established.

## 3. What survival conditioning costs

Use the unrestricted sign-pair estimate of Invisible-histories §2, with ρ=1−39(3−2√2)/256. From any rational slope the probability of the exact zero slope at pair time n is at most 3ρ^floor(n/4). The expected total number of visits to the set H of three zero-slope states, including time zero, is at most M=12/(1−ρ).

Starting in H there is a last visit almost surely, by finiteness of the expectation. Let q_s be the probability of no subsequent return from state s in H. Sum over the time and state of the last visit. The Markov property gives 1 ≤ M max_s q_s. All three starts are available after 1,2 or 111 from high contact, as in Prime-stories. Each opening has fair-sign probability at least 1/8. In the third case the tied second digit has multiplier five because the incoming first positive slot has order strictly above five. In a no-return sequence the first pair cannot start with a tied sign from nonzero β, since that would leave the slope zero. State β=0 never ties. At later pairs the slope is always nonzero, so the interior polynomial decides any tie. Thus every prefix of the escape path is certified at both local places.

Consequently a fair infinite sign continuation of 35 after 000 survives strictly with probability at least

    p = (1−ρ)/96 > 0.000272.

The same lower bound holds for survival up to any finite sign stop. For a fixed exact slope target after the first sign and n pairs, conditioning on strict survival up to that stop, or even forever, costs at most a factor 1/p. In particular the bound 3ρ^floor(n/4)/p remains exponential. This strengthens the previous subsequence entropy argument to positive binary product measure. It applies to the sign-only continuation after 000. It does not bound conditional probabilities under arbitrary specified earlier histories or a ternary source with frequent zeros.

The sign subset has dimension log₃2 in the ternary metric. The stronger prior bound for the full tree remains dim_H S₃₅ > 0.9807502030924. A positive survival probability separately on each sign interval cannot simply be multiplied over linearly many intervals without exponential cost. A proof of full dimension still needs control of such losses or a different construction.

## 4. The progression at 35 and the offset at 8

Normalize by the current first order. At 35 after k zeros, for every k≥3 the orders of the first three slots at both places are

    (1, 2k+1, 2k+7).

At 8 written at width k, just before the final sign of 3^k+8, the corresponding triples for k≥6 are

    zero   (1, 2k−22/5, 2k−22/5+6)
    one    (1, 2k−3,    2k−3+6).

The initial values from proglog are (1,7,13) on both sides of 35 after 000 and (1,7.6,13.6),(1,9,15) at width six for 8. The difference 7/5 between the two J orders of the latter family persists through every further zero before its top sign.

Here is the induction. Put a=ord J≥7. Assume ord K=a+6 and ord r_i>a+2i+2 for i≥3. At the base cases slots 3 and 4 are checked directly, and higher slots follow from the high-contact bounds 4.5Q,9Q. Under zero the residual becomes [X]+Sr. Its first order remains 1. The exact formula J'=K−XJ(X+J) gives a'=a+2. At slot i the carry term linear in the shifted coordinates is −X^(3^i−1)J. This follows by differentiating the integral ghost addition formula in the shifted input at zero, where all positive output coordinates vanish. The only other linear term in the whole output is the shift r_(i+1).

For i=2 the shift has order >a+8. A carry involving only J and X beyond the linear term costs at least 2a+7. A carry containing K costs at least a+6 plus the remaining weight six in factors of cost at least one per factor, with strict improvement over a+8 since K itself costs more than three. Hence the X⁸J term wins and ord K'=a+8. For i≥3 the shift exceeds a+2i+4. A carry with only X and J costs at least a+3^i−1. If it contains r_(j+1) for j≥1, that factor costs ≥a+2j+4, strictly if j≥2. The remaining weight 3^i−3^j needs at least 2(i−j) factors by ternary digit sum. Equality for j=1 would require every remaining factor to be X and 3^i−3=2(i−1), impossible here. This proves the strict tail bound and the induction.

For 737 this predicts the stated unequal input triples. It does not determine its first failing word. The old exhaustive lower limit beyond depth eleven and the two passing depth-fifteen tests stand. The finite threshold experiment at normalized J order six remains a separate question.

## 5. A common separation principle

Suppose a residual has first order d>0 and slot i≥1 at least (i+1)d. After m zeros its first order is d and positive slots have orders at least (i+1+m)d. Shifting gains one step. A carry into slot i contains a shifted factor r_(j+1) with j<i. The remaining weight requires at least 2(i−j) factors each costing at least d. This proves the assertion by induction.

For a fixed suffix B and horizon h, put F=max f(Bw) over |w|≤h, where f is the formal first order. These values are finite by the degree argument of Witt-gold. When m+2>F the positive slots can be discarded for every one of these tests, by polynomial congruence. The readings are exactly d f(Bw). In particular the following simultaneous eventual identities hold on every fixed finite horizon.

* For 3^k+8 use the initial word 2200, m=k−4 and B=1. The pair is (5,4) f(1w).
* For 1+22·3^j at width 5+j use the initial word 10, m=j−2 and B=11200. The pair is (2,6) f(11200w). Since f(11200)=6 this explains the eventual initial pair (12,36).

At 2200 the earlier triple bounds 18,36 suffice. For 10 at zero the first sign on the empty residual gives the scalar lower sequence L_i of Witt-neighborhoods, with first order 2. A zero gives positive orders at least min(L_(i+1),2·3^i), using weighted homogeneity, sufficient here. At one use the variable residual calculation of Witt-memory. The word 10 acts on the variable part by signs −1,+1. The starting bounds L_i, then L_(i+1), then L_(i+2) follow by the same scalar comparison with first orders 2 and 4. The resulting first order is 6 and L_(i+2)≥6(i+1). These seed checks are essential because a single digit 1 alone has a unit at the one place.

This proves eventual stabilization for the family of 11. It does not prove stabilization from j=3 simultaneously for all horizons.
