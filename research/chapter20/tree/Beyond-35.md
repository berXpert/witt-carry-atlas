# What dimension one would mean for 35

Research notes • 31 December 2026

The response for a ternary word of total length n is coordinate n+1 of the Witt sum (1, digits, 0) + [t]. Words read low digit first, keeping all zeros. Write D and E for orders at zero and one. Reflection supplies the second copy of D at −1. A strict path passes at every prefix, with a pass for 35 meaning D/10 = E/8. Two addresses whose common prefix has length n are distance 3⁻ⁿ apart. All results here are research arguments and finite computations. There is no Lean verification of this new work.

## 1. Three possible conclusions

Call the strict boundary S. Let N(n) count its length-n prefixes that extend forever. This differs in principle from counting finite successes that might later become dead ends.

* If S has Hausdorff dimension one, then log₃ N(n)/n tends to one. Otherwise a subsequence of level covers gives a dimension upper bound below one. Thus a uniform selection of extendible prefixes needs asymptotically one trit per digit. This concerns the size of a set, not a probability law of normal digits along every path.
* Positive ternary Haar measure would also make the limiting proportion N(n)/3ⁿ positive. Dimension one alone allows measure zero. For example, require zeros in all square positions. There are 3^(n−⌊√n⌋) prefixes. Uniform independent choices elsewhere give cylinder masses 3^(−n+⌊√n⌋), enough for every dimension exponent below one, although the limiting proportion is zero.
* If 000 is a whole surviving cylinder, the measure is at least 1/27. One may choose any later digits. The three initial zeros then cost a fixed three trits in this encoding. The earlier finite table puts an upper bound 378659/3¹³ on the measure, so positive measure would still be far from success on every input.

A useful weaker route to dimension one is to find, for unbounded n, at least 3^(n−o(n)) distinct equal-length blocks of length n+o(n) that can be freely concatenated after a fixed entry word for that n, with all intermediate prefixes safe. Uniform block choices give dimension at least log₃(number of blocks)/(block length). The initial cost may depend on n. This approach permits occasional failures after 000 and need not prove a positive proportion. Fixed entry cost without repeatable blocks does not suffice. The older arbitrary finite padding theorem alone gives Assouad dimension one.

## 2. Shared geometry on an infinite set

Let f(w) be the order in X starting from the formal Teichmüller residual [X]. The earlier exhaustive identities through length twelve were
$$
D_5(0w)=E_5(0w)=D_7(0w)=E_7(0w)=E_7(w)=4f(w),
$$
$$
D_{35}(000w)=10f(w),\qquad E_{35}(000w)=8f(w).
$$
The first checks of E₇ in the replay also use 550 additional length-fourteen sign words, including both orientations. They were selected from the earlier sign table at formal orders strictly above 3645, a region where the basic leading-term rule has already run out. A direct integer ghost evaluation agrees on all 550. This is a targeted check.

**Common-path theorem.** Both displayed identities hold at every prefix in an explicitly constructed infinite tree of Hausdorff dimension greater than 0.9807458985. In particular the tree admits every length-eight word, with at least one infinite continuation for each. We do not assert that every infinite word is in this tree.

Here is the common starting condition. For a residual r=(X,J,K,L,M,…) at one local place, write d=v(X). A triple (d,u,v) gives lower bounds u·3ʰ and v·3ʰ for coordinates 2h+1 and 2h+2. Z requires u≥3d and v≥4.5d. At a zero, the update is Sr+[X] by Witt addition. From Z the new bounds are at least 4.5d and 9d. From there the next zero preserves these bounds and makes the order of J strictly greater than 5d, since J′=K−XJ(X+J). Call these last conditions the high-contact starting conditions.

The formal residual is fixed by zero. After the first two digits of 5 and 7 we have (4,6,12) by the earlier seed lemma. One zero reaches Z. The next gives the bounds 4.5 and 9 in local units. For E₇ at the seed itself the independent residual calculation gives v(J)=26 with d=4, strictly above 5d. An additional zero puts both places of both factors in the same high-contact conditions. The seed 35 enters Z after its first zero by the previous seed proof, so three zeros suffice for these conditions. Each comparison measures orders only. We do not identify the complete series.

The construction starts at the graph state reached by two zeros from Z. The arguments used from that state require the high-contact conditions just given, not the existence of two preceding digits on the actual input. In the earlier graph this is the plus label with the zero flag set. The special eight-sign transitions use v(J)>5d and the bounds on the other coordinates. The extra tags below require only the same strict inequality or the weaker bounds after one zero. All subsequent certified multipliers are independent of which of the listed residuals was supplied. Thus the tree gives simultaneous agreement with f. Prefixing its paths by 000 preserves dimension and embeds them into S.

## 3. The two complementary memories

Take k≥1 signs a₁,…,aₖ with digits 1,2 interpreted as ±1. Read a₁0…aₖ0. Write a for the last sign and b for its opposite. Compare two final tests, aa0 and bb.

Let j be the last index at which the sign changed, and i the last index at which it repeated. Use h(t)=2ᵗ when that index exists and h=3 for a missing index. Indices begin at one, so a comparison first occurs at two. On inputs immediately after a zero from Z, the two terminal scales are
$$
\lambda(aa0)=8·2^k-h(j),\qquad
\lambda(bb)=8·2^k-h(i).
$$
The first law extends the earlier sign-switch argument to these inputs. The second is its complementary law. Every return doubles d. The first sign of each test doubles again. The aa stop has order 6 times the entering order. For k≥2 one of the two terminal scales is exactly 7·2ᵏ and the other is larger. The pair remembers the length of the most recent run of switches or repetitions.

| Return signs | Last change | Last repeat | aa0 | bb |
|---|---:|---:|---:|---:|
| 111 | absent | 3 | 61 | 56 |
| 112 | 3 | 2 | 56 | 60 |
| 121 | 3 | absent | 56 | 61 |
| 122 | 2 | 3 | 60 | 56 |
| 1221 | 4 | 3 | 112 | 120 |

### Proof

Use the scalar and precision argument in Background/Five-and-35.md and Background/Genealogy.md. At a current order d, O(q) means at least qd. After two or more returns with last sign b the stable residual has
$$J=X^3-bX^4+T,\quad K=bX^6+V,\quad L=X^9+Z_0,$$
where T,V,Z₀ have orders at least 5,7,12 in these units. These estimates apply because the initial bounds 4.5 and 9 exceed the old hypotheses 3 and 5.4. Write S_b for the first coordinate after bb0 and O_b for the opposite pair (−b)(−b). Here the subscript indicates the incoming last sign. Let Rₐ append a0.

The sparse polynomial calculation gives
$$
O_b=S_b-X^7+O(8),
$$
$$
S_a(R_a r)=X^8 S_b+(a-b)X^{14}+O(16),
$$
$$
O_a(R_a r)=X^8 O_b+\mathbf1_{a=b}\, b X^{14}+O(16).
$$
For clarity, if A=J−aX² and B=K+aX⁴+X⁵−X⁷−aX⁸+aJX²A through order eight, the pair stop is B−aA². For the extra zero the next coordinate contributes −aX⁶ modulo O(8). Substitution of the stable form and the return coordinates of the preceding proof yields the three expressions. returncheck.py verifies the identities in the truncated weighted polynomial ring for all four sign pairs. In particular the last two formulas have their nonzero degree-14 correction in opposite cases.

Each current terminal test has order at least 7d and strictly below 8d once k≥2. If the correction is present it wins outright at 14d, or seven times the new order. Otherwise the old order increases by exactly 8d. The deficit from eight times the new order is therefore either reset to the new order or conserved. The first two return lengths follow directly from the jets in bases.py. At k=1 both terminal orders are 13. At k=2 they are 29,28 for a repetition and 28,29 for a switch. Induction proves both laws.

## 4. A contact condition with more coordinates

The earlier curves J=−X⁵/(1±X) controlled four critical sign words. At a general Z input the next calculation can depend on higher residual coordinates. Write
$$H=X^4K+X^9-X^6J+J^3-L.$$
Use weights (1,3,4.5,9,13.5,27,…) for (X,J,K,L,M,…). With F the first coordinate after the indicated word, the following leading jets are exact.

| Word | Leading expression | Remainder order at least |
|---|---|---:|
| 1022 | X⁴H | 13.5 |
| 10110 | X⁴H | 13.5 |
| 102011 | X²⁰H | 29.5 |
| 101222 | X²⁴H | 33.5 |

This is a contact hypersurface. Keeping X,J fixed can leave the outcome undetermined. For example, at J=K=0, setting L=0 gives order 13 on 1022. Setting L=X⁹ cancels that term. These are formal residual examples. They do not assume both inputs occur among the 81 seeds.

After the first zero of 35 the orders of H at zero and one are 94 and 80, or 9.4 and 10 in their respective units. Thus at zero these four words give normalized orders 13.4,13.4,29.4,33.4. At one the remainder bounds alone already force strictly higher normalized orders than these. This explains the common fractional part and disagreement. At either place of 5 and 7 the order of H is 36, exactly nine normalized units. After a zero from any Z, all terms in H except X⁹ have weight above nine and the same conclusion holds.

The two shortest tests agree to more than the displayed precision. Direct subtraction gives
$$F_{10110}-F_{1022}=-X^{14}+O(14.5).$$
The fifth coordinate M occurs in both at weight 13.5 with the same coefficient, and cancels in their difference. In particular the orders agree when either is below 14, while they cannot both exceed 14. At J=K=0 and L=X⁹, taking M of order 13.5 instead of zero changes the common order to 13.5 (use an even seed order to realize this weight).

## 5. Certificate for the new dimension bound

The previous graph has 64,272 reachable states. The new one is a deterministic extension, with the previous valid edges taking priority. It uses the same strictly local estimates for each place. Here are the details needed to audit the added edges.

**Finite contact tests.** Start with the bounds after a zero from Z, i.e. weights 1,4.5,9,13.5,27,… in units of the first order. candidates.py lists earlier undecided stops of lengths six through eight, using a first sign 1 and including the other orientation by symmetry. The identity F_{−w}(−r)=−F_w(r) follows by negating the integral ghost equations. Of these 102 representatives, two are the old contact-curve tests that require the stronger starting condition and are left to the old graph. For the other 100, and then 44 additional representatives at length eight, the least-weight polynomial is a single signed power of X. This supplies 288 oriented local tests. These counts describe rules, not distinct reachable states. The search for candidate weights uses the formal table. Certification uses the independent-variable polynomial, not that numerical guess.

For the polynomial calculation the pending Witt suffix is y with r=y−Vy, V denoting Verschiebung. Its initial ghost hᵢ is the sum of 3^(i−k) rⱼ^(3ᵏ) over j+k≤i. At step i take A=hᵢ/3ⁱ modulo three, lifted to integers. For each later ghost hₘ subtract 3ⁱ((A+b)^(3^(m−i))−b^(3^(m−i))) for next digit b. Coefficient lifting is legitimate since changing A by a multiple of three changes the powered term by a multiple of 3^(m−i+1). Discarding monomials above a positive weight cutoff is reduction by an ideal. extract.cpp and poly.cpp use the stronger weights above. layer.cpp uses the weaker Z weights of Section 4. Weights printed are doubled to avoid fractions. The last coordinate on the retained ordinary test jets lies above the cutoff. The weaker-weight calculation prints the last coordinate explicitly.

**Continuations from tested words.** At earlier prefixes we use the common multipliers of the old graph, or of the first extension in the case of the additional 44. The formal residual is one admissible input, so its orders give the same values. The earlier labels after a zero from Z are the plus state and the zero flag. The extra second-zero history can only activate the old eight-sign rule. Its additional words are excluded from the first list. We keep all applicable recent starting positions in the transition code.

For one digit put f = min(u,2d) for a sign and min(u,d) for zero. New bounds are
$$u'=\min(v,4d,3f),\quad v'=\min(3u,6d,3u').$$
For zero omit 4d and 6d. This follows from the scalar order estimates and homogeneous lower-coordinate carries. The first order is the certified one, which may exceed f. When a following sign or zero has strictly smaller scalar order than u its first order is therefore known. If the shifted coordinate is strictly smaller we use it only when the bound is known sharp. The diagonal check in diag.py follows a single coordinate from the scalar that supplied its unique leading term. At index k the shifted and scalar lower bounds are compared with the carry lower bound
$$\min_{0\le j<k}3^{k-j}c_j,$$
where c₀=f and the other cⱼ are the uniform output bounds before any extra cancellation. This is the minimum input order per unit of Witt weight times the desired weight. A strict winner preserves or creates sharpness. Ties are not inferred, except for a zero at equal order independently checked by its polynomial. A state with u≥1.5d and v≥3d can take a zero back to Z. The code includes only the exits justified by these tests.

**Arbitrarily many isolated returns.** The graph remembers enough of a chain from Section 3 to know when a hitherto rejected opposite pair or matched pair followed by zero is covered. The exact numerical multiplier can depend on the length of the chain. The graph needs only equality and the range. After the final pair the odd order is exactly six in the final entering units and the bounds are (6,12) on the positive odd and following even coordinates. This follows from the tied-pair calculation in the earlier return proof. At an opposite stop m in [7,8), either kind of digit gives order six with positive bounds (12,18), then zero reaches Z. For the matched pair the following zero gives m in [7,8) and positive bounds (12,18). Two more zeros suffice to return to Z. The graph uses these conservative exits.

**Counting.** From the high-contact entry the construction accepts 6,561 of 6,561 length-eight words, 473,981 of 531,441 length-twelve words and 304,109,157 of 387,420,489 length-eighteen words. Excluded words are undecided. In particular this is not a census of genuine failures. Every state has an outgoing edge.

The first extension has 64,765 states. The second has 64,819. Let M count labeled edges of the second and take v=M⁹⁶1. The exact componentwise comparison in graph/expanded.py gives
$$
Mv\ge 2.9372080760151\,v.
$$
Choose an outgoing digit with probability proportional to its destination weight. A path of length n then has probability at most max(v)/min(v) times 2.9372080760151⁻ⁿ, by telescoping. This estimate works from every entry state. The cylinder mass bound and rational logarithm audit give
$$
\dim_H S\ge \log_3(2.9372080760151)>0.9807458985 .
$$
We use the previous graph's soundness and the residual lemmas as research inputs. Neither this estimate nor the improvement over the old certificate implies convergence to one.

## 6. What a factor remembers, and what a product exposes

Take w⁺=12221112, w⁻=21111221, with 2 and 17 unpadded and 34 padded by 00. The factor profiles coincide at each corresponding prefix. Their final orders are (282,282) and (828,972). The product profiles are respectively (1152,1152) and (1158,1160), as in the earlier study.

**Persistence theorem.** There is a set of common infinite continuations of dimension greater than 0.9807458985 for which the two complete factor histories remain identical forever, but the first product continues to scale and the second continues to disagree at every stop from the witness on.

For the proof use the following initial bounds, absolute rather than normalized.

| Seed | At zero | At one |
|---|---|---|
| 2 | (2,6,12) | (2,6,12) |
| 17 | (6,18,36) | (8,18,36) |
| 34 after 00 | (8,36,72) | (8,36,72) |

After the first digit 2, the scalar bounds give (2,4,6). The three zeros of seed 2 give the first row. For 17 the first two digits 22 have bounds (5,6,12) and (4,6,12). The next sign gives positive bounds (12,18) and the final zero gives (18,36). For 34 the two digits 12 give (4,6,12) at both places. The next zero and sign give (8,16,24). A zero gives (8,24,48), a Z state, and another gives the row. The first orders are independently checked in hlog. Use the actual orders along the two words and propagate the bounds by Section 5. check34.py verifies the following terminal lower bounds.

| Seed and place | Least bound at J | Following even bound | Largest first order |
|---|---:|---:|---:|
| 2, either | 324 | 648 | 282 |
| 17, zero | 972 | 1944 | 828 |
| 17, one | 1296 | 2592 | 972 |
| 34, either | 1296 | 2592 | 1160 |

Two further zeros preserve all readings and reach Z in every case. Two more zeros give the common high-contact entry. Append any infinite path of Section 5. The same multipliers apply to every local input. They preserve equality on the factor side and preserve both the equality and the inequality on the product side. A fixed finite prefix does not change the dimension. This proves the claim about the paired histories, without claiming that every ambiguous history belongs to this family.

**The minimum extra information.** The two orientations require at least one bit. Through length ten there are seven conflicting complete-history classes and 40 conflicting unordered word pairs for 34 on the 88,573 stops. A single flag recording whether the first extension digit equals 1 separates all of them, even for the full pair of product orders. On the two infinite families above it also identifies the orientation forever. This does not prove one bit sufficient for all addresses at all depths.

For a first nonzero digit b, the flag can be read from the leading coefficient at degree four for seed 2 at zero. The sign update starts with J−bX². Here X has order two, J has order at least six and the leading coefficient of X squares to one. Thus the coefficient is −b in the field. A zero first digit is already visible in the order (two instead of four); the empty word is separately known. For all 104 eligible factorizations through eight digits, the nine full-history conflicts for the raw-order problem are also separated by this first-digit flag.

**Tensor interpretation.** Form the endpoint failure tensor over the extension digits, taking entries 0 or 1 in the ternary field. Its successive matrix-cut ranks at length eight are all one. Only 21111221 and 21112221 fail, forming a product of one-coordinate constraints. At length ten the failure ranks are (1,1,1,1,1,1,2,3,2). The success tensor has ranks (2,2,2,2,2,2,3,4,2). The first-digit flag has rank one at every cut. This separates the cost of supplying the missing observation from the geometry of the whole output function. These are ranks of endpoint indicator tensors, not a complexity bound on all multiplication circuits.

## Scope

The attached archive includes exact jet outputs, graph code, arithmetic tables, a short replay, and the earlier research dependencies. The two all-word identities for 7 and the full 000 cylinder of 35 remain open. A next proof target is to bound the loss of precision when successively canceling H and the higher-coordinate corrections, or to construct repeatable blocks whose reset cost is sublinear.
