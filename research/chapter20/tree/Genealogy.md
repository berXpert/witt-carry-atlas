# What does 35 remember about 7?

Exploratory research • 31 December 2026

All addresses are low digit first. A seed has four ternary digits, including any high zeros. For a total word of length n the response is coordinate n+1 of the Witt sum (1, digits, 0) + [t]. Let D and E denote orders at zero and one. Reflection gives the same order at −1 as at zero. The two scales are D/D₀ and E/E₀. A strict path requires equality at every prefix. Its first failure is the shortest prefix where they differ. The metric assigns diameter 3⁻ⁿ to a cylinder of n extension digits.

The starting pairs for 4, 5, 7, 16, 22 and 35 are (5,12), (4,4), (4,4), (6,8), (6,6) and (10,8). All counts here are finite. The return and entropy arguments are research proofs using earlier residual and graph results. No Lean verification.

## I. How the 96 losses are related

35 rejects the single digits 1 and 2. Its 0 branch has the same labeled strict tree as 22 and 16 for twelve more levels. All three have 378,659 living leaves there. For 35 the full denominator is 3¹³. This observation has a sharp limit below.

Let w denote the address with that opening 0 removed. At a first failure of 22 write m = D₂₂(w)/6 and s = |E₂₂(w)/6 − m|. The following ledger holds on every one of the 94 rows of genealogy.csv. Both 5 and 7 have the indicated pair.

| E₂₂/6 | (D₇,E₇) | s=1 | s=3 | s=9 | Total | At depth 13 of 35 |
|---|---|---:|---:|---:|---:|---:|
| m − s | (4m − 4s, 4m − 4s) | 32 | 24 | 12 | 68 | 26 |
| m + s | (4m + 2s, 4m + 4s) | 6 | 16 | 4 | 26 | 20 |

In both rows D₃₅(0w) = 10m − 6s. Thus D₃₅ modulo five equals −s modulo five, which cannot vanish for any power of three. This explains the residue test **on the observed rows**. It needs a genuine nonzero discrepancy. When the disagreement disappears the residue test can change with it.

Of the 94, 74 coincide with a first loss of 4, while 4 has already failed on the other 20. For 4 itself the D divisible by five test misses 386 of 392 first losses. Instead E is 6 modulo 12 on all 392 and divisible by 12 everywhere live. This uses a single bit of E/6, the parity, on reachable checks. It is enough to replace the D test through depth twelve. The six where D does catch a loss are precisely its simultaneous first losses with 7. Removing an initial zero from the strict tree of 4 gives the labeled tree of 7 through eleven more digits.

## II. An infinite calculation with changing signs

Start from 35 after 0, or directly from 22, 5 or 7. Choose k ≥ 1 signs a₁,…,aₖ in {1,2}. Read each as a block aᵢ0. Append aa0 where a = aₖ. Every proper prefix passes. Set N = 8·2ᵏ.

**Constant signs.** The final scales are as follows. In this table a is the digit.

| Seed | D scale | E scale |
|---|---:|---:|
| 35 after 0 | N − 13/5 | N − a |
| 22 | N − 2 | N − 3 |
| 5 and 7 | N − 3 | N − 3 |

The discrepancy between 22 and 35 at zero is always 3/5. Inside 35, E scale minus D scale stays 8/5 or 3/5. In 7 the scales agree.

**At least one switch.** Let j be the index of the last changed sign, counting from one, so aⱼ differs from aⱼ₋₁. All eight scales are exactly

$$8·2^k-2^j.$$

Thus 2ᵏ−2 of the 2ᵏ choices pass the final test. The earlier signs can be forgotten for this measurement once the last switch is known.

### Proof

Use the prior residual update r ↦ Sr + Dₐ(X) in Witt addition, with X = r₀, d = v(X) and O(m) denoting order at least md. Here Dₐ is a scalar vector. Let J,K,L be the next coordinates. Use signs ±1 in the field. Write Rₐ for a0 and Fₐ for the first coordinate after aa0. Background/Five-and-35.md gives the scalar precision and carry bounds.

The initial bounds at odd and following even indices 2h+1 and 2h+2, in units d·3ʰ, are at least 3 and 5.4. For 35 after zero use the earlier calculation. For 22 the triples before the last zero are (6,12,18) and (6,18,36), giving at least (6,18,36) after it. For 5 and 7 after two digits the triple is (4,6,12). Two zeros give at least (4,18,36) using the shift and weighted carry bound. These seed calculations are recorded in the background notes. A sign doubles the order and zero preserves it, restoring bounds 3 and 6. Only J = O(3) is needed initially.

Write A,B,C for the sign output and Y,H,I,P for the return. The earlier scalar expansion gives
$$
A=J-aX^2,\quad B=K+aX^4+X^5-X^7-aX^8+aJX^2 A+O(9),
$$
$$
C=L-aX^6+aX^{10}+X^{11}+O(12),
$$
$$
Y=A+B,\quad H=C-ABY,\quad I=aX^{12}+X^{15}+O(16),\quad P=Y^9+O(24).
$$
The first return has H−Y³ = O(8), I−aY⁶ = O(14). These only use the initial bounds above and Y = −aX²+O(3). After the second and subsequent returns with latest sign b, in the new input units,
$$J=X^3-bX^4+T,\qquad K=bX^6+V,\qquad L=X^9+Z,$$
with T,V,Z of orders at least 5,7,12. Indeed the second substitution gives H−Y³+aY⁴ = O(10) irrespective of the preceding sign, and the order doubles. At the test bb0 the orders after b and bb are 2d and 6d, since B−bA² starts with bX⁶. The k=1 case is checked directly.

Substitute that stable form into the return calculation. The mixed term omitted by restricting to a constant sign is explicit.
$$
F_b(r)=V-X^2T+O(8),\qquad
F_a(R_a r)=X^8(V-X^2T)+(a-b)X^{14}+O(16).
$$
The sparse field computation in identity.py checks both signs. To see why this precision suffices, the second coordinate after aa is −aX⁶+O(8), so use B−aA²−aX⁶ for the test. Errors of order 12 in H enter the new test with at least four additional units. All other omitted terms obey the scalar and carry estimates in the previous proof.

For equal signs, any deficit 8d−v(F_b)>0 is preserved since the new first order is 2d. For unequal signs the displayed degree-14 term strictly precedes the terms of order at least 15. The deficit becomes 2d, exactly the new first order. The starting cases k=1,2 are direct short evaluations. At constant signs the raw deficits for D,E are (26,8a), (12,18), (12,12), (12,12) respectively. At k=2 with a switch both deficits equal four times the corresponding seed order. Induction gives the claimed formulas. The replay also checks every sign string through k=4.

## III. When the two factors disagree

The D columns of 5 and 7 agree on all 797,161 stops through twelve digits. The two strict trees coincide, including their labels, and have 90 first losses. At those losses the two E columns differ 64 times. All 90 have D₇ ≡ 2 modulo 4. The gap g = E₇−D₇ has a much simpler distribution than the analogous gap of 5.

| g | 2 | 6 | 18 | 54 |
|---|---:|---:|---:|---:|
| Count | 6 | 52 | 24 | 8 |

On every stop through eleven digits, including stops below earlier losses, both 5 and 7 after an extra opening zero have both local orders equal to E₇(w). The seeming symmetry of their successful labels hides this asymmetry of the raw orders. It is a finite observation.

### A prediction that broke

Of the 90 losses of 7, the 26 with E₅ = E₇ are exactly the simultaneous first losses of 22. The other 64 begin with 1222 or 2111. In all 64, 22 has already failed at digit four. We tried adding one zero before w for 22 and two for 35. The first 20 available examples transferred. For the remaining 44, before evaluating them, we predicted D₃₅(00w) = 5E₇/2 + 2g, D₂₂(0w) = 3E₇/2 + 3g, E₂₂(0w) = 3E₇/2. The saved file pred contains these three predictions in order.

Forty triples were correct. The four exceptions are 122212121111, 122222121111, 211111212222, 211121212222. All have g = 54. Four other words have exactly that same gap and obey the prediction. The difference is the ordering of the two E readings.

For w = 122212121111 we get the following. The initial zeros in the address column are additional digits.

| Seed | Address | D | E | D scale | E scale |
|---|---|---:|---:|---:|---:|
| 5 | w | 4914 | 4932 | 1228.5 | 1233 |
| 7 | w | 4914 | 4968 | 1228.5 | 1242 |
| 16 | 0w | 7398 | 9864 | 1233 | 1233 |
| 22 | 0w | 7398 | 7452 | 1233 | 1242 |
| 5 and 7 | 0w | 4968 | 4968 | 1242 | 1242 |
| 35 | 00w | 12330 | 9864 | 1233 | 1233 |

Each proper prefix of 0w passes for 22 and 16, and each proper prefix of 00w passes for 35. This refutes indefinite equality of 22 and 16 at depth thirteen, the first possible level after the complete census. It also refutes indefinite equality of 22 and the zero branch of 35. It is consistent with 22 being the labeled intersection of 16 and 5. For all four exceptions, the three next digits after 00w for 35 give scales 1233, 1458, 1458. No immediate delayed failure appears.

### Revised arithmetic rule

Write p = E₅(w), e = E₇(w), g = e − D₇(w). The following is a **conjectured formula**, fitted after inspecting the exceptions.

$$
\begin{aligned}
D_{35}(00w)&=\min(5p/2,\ 5e/2+2g), & E_{35}(00w)&=2p,\\
D_{22}(0w)&=3\min(p,e+2g)/2, & E_{22}(0w)&=3e/2.
\end{aligned}
$$

The 35 formula holds on all 88,573 stops through |w| = 10. It also holds on all 265,528 available stops through eleven, including that smaller sample. The 192 omitted stops lie below prior failures. The 22 formula holds on all 265,720 stops through eleven. The 35 formula works on all 90 first losses of 7 through twelve, including 20 additional depth-fourteen addresses evaluated after proposing the correction. The 22 formula works on all 44 original prediction targets. These overlapping samples are not a complete depth-fourteen census.

If the first line holds, the nonnegative scale gap inside 35 is
$$
\frac{E_{35}}8-\frac{D_{35}}{10}
=\frac{\max(0,5(p-e)-4g)}{20}.
$$
Thus 7 supplies a threshold. On the 90 losses, the 60 positive p−e are all at least 2g. All 60 transfer to first failures of 35. The 26 ties and four negatives all pass. The simpler sign test is justified on those 90 only. A positive difference smaller than 4g/5 would give a different answer.

The number 35 therefore distinguishes the order of its factors' readings in this experiment even though the factorization is commutative. The roles are identified by the two specific seeds. This is not a multiplication rule for arbitrary products.

## IV. What would prove dimension one?

The earlier graph gives a strict Hausdorff lower bound greater than 0.97857456. The Assouad dimension is one. The following two reductions concern Hausdorff dimension.

**A precise sufficient condition in the factors.** If the formula for 35 holds for all words, the strict 00 branch is exactly the tree on which every prefix satisfies 5(p−e) ≤ 4g. In fact it suffices to establish that the inequality implies scaling at each stop reached in this branch. If the first violations have total ternary cylinder mass less than one, then the 00 branch alone has positive measure. In particular, proving the rules for 5 and 7 after zero and the 35 transfer everywhere would give a whole cylinder 000, since the two factors then have identical pairs with g = 0. Neither all-depth step has been established.

**A weaker combinatorial target independent of the transfer conjecture.** For a word v let c(v) count adjacent 00 pairs, counting overlaps. In all 94 stripped words the count is zero. The 40 new stripped first failures have zero such pairs too. It would suffice to prove that all sufficiently long first losses of 35 have c(v) ≤ |v|/25, even allowing an exceptional family of growth at most 2.93. Here we can count the entire word since removing its leading zero changes the count by at most one.

To prove this, weight every occurrence by t = 9/20. With states previous nonzero and previous zero, the sum of weights has transition matrix
$$M=\begin{pmatrix}2&1\\2&t\end{pmatrix}.$$
Its positive eigenvalue ρ is (2+t+√((2−t)²+8))/2. Words with at most n/25 pairs each have weight at least $t^{n/25}$, so their number is at most $C(ρ t^{-1/25})^n$. The base is below 2.93, verifiable by ρ < 2.83765 and (2.83765/2.93)²⁵ < 9/20.

Let bₙ be first losses and Aₙ the number of live depth-n words. If the strict tree has zero Haar measure, disjoint first-loss cylinders imply Aₙ = ∑_{j>n} bⱼ 3ⁿ⁻ʲ. For any 2.93 < r < 2.93020985, a first-loss growth bound of 2.93 then forces Aₙ = O(rⁿ). This contradicts the previous certified subtree growth of at least 58604197/20000000. Positive measure in the ternary metric implies Hausdorff dimension one. This argument allows rare arbitrarily long runs of zeros. The missing result is control of their frequency on first losses.

The 40 new first losses imply a measure upper bound (3·378659−40)/3¹⁴. The constant-sign family already supplies two other losses at depth fourteen, which start 01 and 02. Thus one can replace 40 by 42. An upper bound on measure does not give a dimension lower bound. The return calculation controls just one structured family and cannot count all first losses.

## V. Extracting the zero-place geometry of 52

For a k-digit low block c, test y = 3ᵏ·52+c at width k+4. We require Dᵧ(w)/Dᵧ(∅) = Eᵧ(w)/Eᵧ(∅) = D₅₂(w)/12. Earlier work excluded lengths one through six through seven further digits. Of the 2,187 length-seven candidates, 543 survive all words through three more digits. At 111112 they need 426/12 = 35.5. The D ratios alone range from 135/4 to 1101/32, all strictly smaller. So length seven fails already with this set of tests of maximum depth six. There is no all-length impossibility proof.


At length eight, 1,543 of 6,561 survive the two-digit screen. I tested the complete subfamily c < 729 further. All 716 screen survivors in that subfamily fail the same challenge. The remaining 827 candidates outside that subfamily are unclassified here.

## Replay

The archive includes raw order tables, analysis, the original predictions, observed orders, scalar audit, visual generator and local ghost programs. Start with README.txt. The first 96 words are in first.json. The 94 nontrivial ones are expanded in genealogy.csv. The 90 cases for the factors are in seven.csv. The two CSV files use different addresses for 35.
