# Conservation in 34 and the dimension problem for 35

Research proof and computational checks. All results below use the residual identity and scalar estimates in the previous bundle, especially D/Background/Witt-neighborhoods.md, Witt-primes.md and Witt-tensor.md. No Lean verification. Words are in extension order. Zeros count. At the local places 0 and 1 use the order of the Witt response, denoted by D and E. Give 2 and 17 the extension w and 34 the extension 00w, after each seed has been written to four ternary digits. A factor history records the four factor orders at every stop.

## 1. Conservation theorem

Start with the two twelve-digit words

    122221111222       122222222111

To advance a word replace its last sign β by three copies of its opposite. Thus the words at each even n≥12 are two tests with a changing terminal digit, not nested prefixes. The complete factor histories agree at equal lengths. Before the last digit the two product histories also agree. Set q=3^(n/2−1). The final orders are

| Reading | First orientation | Second orientation |
|---|---|---|
| 2 | (10q+12,10q+12) | same |
| 17 | (30q+18,36q) | same |
| 34 | (40q+72,40q+72) | (40q+78,40q+80) |

The conserved difference is exactly the initial pair of orders of 17. The proof explains the persistence of the difference and takes its initial value from a finite calculation. No general factor law identifying that initial value is assumed.

### Local mechanism

Signs 1 and 2 mean +1 and −1. Work in the perfect closure over the local series field, using the extended valuation. For Q=3^h let A_h and B_h be the Q-th roots of residual coordinates 2h and 2h+1. Put A=A_0, B=B_0, d=ord A. Here O(c) means order at least cd relative to the current d. At odd sign lengths we have ord A_h=d and B_h=O(2). Track β starting at the first sign and changing to β−a on reading a pair a,c. The first leading relation is B_h=β A_h²+terms above 2. A terminal sign β when nonzero reads exactly B−β A².

We need uniform bounds on the differences between the slots h. The following pair formulas hold with errors uniform in h.

    A'_h = A_{h+1}³ + a A⁴ − c(B−a A²)² + O(5)
    B'_h = B_{h+1}³ − a A⁶ + O(8).

Indeed one sign sends the unrooted residual to the Witt sum of its shift and the scalar D_a(A). In root units the intermediate even entry is B_h−aA²+O(3) and the odd one is A_{h+1}³+aA⁴+O(5). Its first entry is exactly B−aA². Before cancellation the intermediate bounds are 2 and 3. Homogeneity with weights 3^j bounds intermediate carries into positive even and odd slots by 3 and 6 in root units respectively. At the next step the bounds are 3 and 6 and carries into positive even and odd slots have orders at least 6 and 9. The intermediate even error of order 3 cubes to order 9. The second scalar contributes its even square with error of order at least 6 and its odd contribution begins at 8. This proves both formulas using the earlier scalar estimates. In particular d'=3d and the leading relation propagates, including when β−a=0.

For both places of 2 and 34 and the zero place of 17 we will have, by the fifth sign and thereafter,

    A_h−A = O(5/3),        B_h−B = O(8/3).                 (1)

For the one place of 17 we instead use

    A_h−A = O(3/2),        ord(B_h−β A_h²) = 9d/4.        (2)

Here is the starting verification. This also details why an unbounded coordinate tail is covered. In the next two paragraphs use units of the seed order before the first sign and denote its first coordinate by X. A triple (d,u,v) gives the first order and lower bounds uQ,vQ at indices 2h+1,2h+2. See D/Beyond-35.md sections 5–6 for the seed bounds and update. At 34 after 00, the positive bounds in seed units are 4.5 and 9. For 2 three zeros follow the first digit. Before the last zero the bounds are at least 3 and 6 in seed units. After it the first positive order is at least 5 by the zero formula J'=K−XJ(X+J), and all higher odd slots have order at least 6 in root units by homogeneity (the positive even bound after the zero is at least 9). In particular for both seeds the shifted odd entries are above 10/3, and the shifted positive even entries at least 6.

At zero for 17 the digits are 2210. In the original parameter s the empty first term starts with −s. After the first 2, even coordinates have leading s^(2Q) with remainder of order at least 3Q, from the scalar even expansion and the empty higher bounds min(L_j,3^j) in Witt-neighborhoods.md. The odd bounds are 4Q. After 22 the odd coordinates have leading s^(6Q) with remainder at least 8Q by shifting, since the other scalar begins at 8Q and lower carries start at 12Q. After 221 the even coordinates have this same expansion (the scalar starts at 10Q and positive even carries at 12Q). After the zero the odd entries therefore start with s^(18Q) with errors at least 24Q. At h=0 use J'=K−XJ(X+J) with ord X=6 and ord J≥12 before the zero. For h>0 the positive even output bounds 36Q imply the needed carry estimate. The new seed order is 6 and its positive even bound is 36. Thus the shifted odd roots agree through terms below 4 in seed units, including their common order-three term.

After the first extension sign the new order is twice the seed order. In old units the even scalar roots through orders below 10/3 are −aX²+ε_h X³, with ε_h constant for h≥2. The odd roots below 6 are aX⁴+X⁵. These are the endpoint formulas in Witt-tensor.md with the following gap check. For 3Q<k<(10/3)Q the 3-adic valuation of k is at most h−2, and for 5Q<k<6Q it is at most h−1. The normalized ghost coefficient bound j−floor(log₃(k−1))−v₃(k) is positive in both intervals at the respective indices 2h,2h+1. Earlier lifted powers start at 4Q and 6Q or later. Carry orders at positive even and odd slots are at least 4 and 6 in old units. Consequently (1) holds between any two slots h≥2 after this first sign, with 5/3 and 8/3 now measured in new units. Subtract the pair formulas between slots. Common terms cancel and cubing triples the absolute precision while d also triples. Each pair moves the valid tail one slot left. This proves (1) after two pairs and preserves it thereafter.

At one for 17 the first digit 2 leaves order 2 and bounds L_j as in Witt-neighborhoods.md, where L_{2h}=2Q and L_{2h+1}=4Q. Thus after 22 the even coordinates have exact orders 4Q by strict scalar dominance (shift ≥6Q and positive even carries ≥6Q). Odd orders are ≥6Q. The next sign gives exact odd orders 12Q by shifting, with scalar ≥16Q and carry ≥18Q. Its first order is 8 and positive even bounds are 18Q. The zero preserves order 8, gives odd bounds 18Q and exact positive even orders 36Q by shifting with carries ≥54Q. For the next sign we need the odd inputs at least 3Q in seed units to get the A spread in (2). The bound 18Q alone would be insufficient. In fact the odd bound after 22 is ≥8Q, since at the first digit the positive even bound is ≥6Q from SR+[Y₀] with R as in Witt-neighborhoods.md (shift ≥12Q at index 2h+2 and carries ≥18Q). Hence after 221 the even orders are ≥8Q and after 2210 the odd bounds are ≥24Q. The first extension sign gives A spread at least 3/2 and B_h−β A_h² of exact relative order 9/4 from the shifted even entry of old order 4.5. The scalar correction and the cost of replacing the leading square by A_h² start at old order 5. Under a pair the spread persists by subtraction. In B'_h−(β−a)(A'_h)² the cube of the previous error has order 27/4, and other corrections start at 7 or higher (the difference of sixth powers starts at 7.5). This proves (2).

### The conserved excess

Assume (1), β≠0, and

    ord(B−β A²) = 5d/2 + δ,          0 < δ < d/2.

Put a=c=−β. Then β'=a, and with T=B−β A² the pair formulas simplify to

    A' = A_1³ + A²T + O(5)
    B' = B_1³ − aA⁶ + O(8).

In the first equation the terms of order four cancel and the discarded T² has order above five. In the second, replace B_1 by β A_1²+T_1. By (1), T_1−T has order ≥8d/3. Thus T_1³ has order at least min(15d/2+3δ,8d), strictly above 15d/2+δ. The difference A_1⁶−A⁶ has order ≥8d since it is the cube of a square difference. On subtracting a(A')², the unique lowest surviving contribution is a A_1³ A²T at order 15d/2+δ. Its coefficient is nonzero. Therefore

    ord(B'−β'(A')²) = 5d'/2 + δ,      d'=3d.

This is an exact induction. The intermediate sign has order 2d, so all new intermediate stops agree between the two orientations whenever their starting d agrees. The final test uses β'=a, which accounts for replacing the last digit by three opposite digits. At the exceptional place (2) the terminal test always gives 9d/4 instead.

The finite base at length 12 is checked by confirmation and the independent tree traversal f12,p12. The penultimate orders are 972,972,2916,3888,3888,3888. The five ordinary excesses are 12,12,18,72,72 on one side and 12,12,18,78,80 on the other. They meet the strict hypotheses. At one for 17 the order is 8748 on both sides. This proves the table and the factor histories by induction.

## 2. The moving bit and the second gap

The same lemma propagates other starting pairs. For example take 122211121112 and 211112211112. The factors give (2466,2466),(7344,8748) on both sides. The product gives (9936,9936) and (9954,9960). The ordinary product excesses are (216,216) and (234,240), so the gap (18,24) persists under the same replacement. This is three times the original gap. The factor histories match through the starting length and all subsequent tested lengths by the preceding argument.

lines.py filters sign words at 8,10,12 for the correct final sign and positive product excesses below d/2. Among the resulting pairs with matching full factor histories and different first product orders it checks the remaining excess conditions and that both digits 6 and 7 distinguish the orientations. It finds 4,8,104 unordered pairs respectively. At 12 there are 24 gaps (6,8) and 80 gaps (18,24). Counts need not represent independent lineages. No extension in this construction changes either of the two observed digits. Thus either flag separates each such continued pair forever. This is a pairwise statement, not a proof against new collisions between arbitrary families. The earlier exhaustive census through twelve, including zeros, still applies. Universal one-bit sufficiency is open.

## 3. A branching criterion for dimension one

Use the high-contact input class from D/Beyond-35.md. In units of its first order, positive odd and even bounds are 4.5·3^h and 9·3^h at coordinates 2h+1 and 2h+2, and the first odd order is strictly above 5. This is reached from 35 after 000, and the formal residual [X] belongs to it. Let a prefix language, including the empty word, be uniformly safe: every input in this class has the same first order multiplier f(w) at every included prefix. Track (d,u,v) in initial units, starting at (1,4.5,9), by the recurrence in D/bounds.py with actual first orders. Assume at each node

    3d ≤ 4u,       3d ≤ 2v.

If the number N_n of length-n words has limsup log₃(N_n)/n = 1, then the strict boundary for 35 has Hausdorff dimension one. No sharpness hypothesis on u and no separate block return assumption is needed.

Proof. Infinitely many levels n with log₃(N_n)/n approaching one have N_{n+1}/N_n ≥ 5/2. To see this, put b_n=n−log₃ N_n. It is nondecreasing. Choose m with b_m=o(m) and look from floor(m/2) through m−1. A ratio below 5/2 costs at least log₃(6/5) in b, so only o(m) of these levels can have such ratios. At a chosen level at least half the parents have all three children, since other parents contribute at most two each.

At any such parent, the digit 0 reads X+J and the sign 1 reads J−X² in the current residual. At least one order is ≤d since their difference X+X² has order d. Make the choice on the formal input. Uniform safety transfers that same choice and order e≤d to all inputs. For either digit, the update gives

    u' ≥ min(v, 4d, 3u, 3d) ≥ 1.5d,
    v' ≥ min(3u, 6d, 3u') ≥ 2.25d.

Two zeros now preserve e and reach Z. After one the odd bound is ≥2.25e and the even bound ≥4.5e. After two they are ≥3e and ≥4.5e. Two further zeros restore the high-contact class. Every parent thus gives a safe repeatable block of length n+5, including every intermediate stop, even if the added zeros leave the original language. Arbitrary concatenations give dimension at least log₃(N_n/2)/(n+5) by uniform block masses. Let n tend to infinity along the selected levels. The ambient upper bound is one.

The proof uses only u≥d/2 for the first inequality on u', but u≥3d/4 supplies the stated v' bound. In fact u≥d/2 and v≥1.5d already give u',v'≥1.5d, which is enough for the same two zeros. Thus the sharp four-thirds value is not essential for this reset mechanism.

## 4. What the entropy calculation leaves open

Define L_n = 1−N_{n+1}/(3N_n), the fraction of possible outgoing digits lost at each level. Exactly

    n−log₃ N_n = sum over j<n of −log₃(1−L_j).

If every node has a child then 0≤L_j≤2/3 and the summands are bounded above and below by fixed positive multiples of L_j. A subsequence on which average loss goes to zero suffices under the hypotheses of Section 3. Thus a fixed fraction of all children need not survive uniformly at every single level. The point is to control cumulative loss across levels. For the old graph, counts gives level, population, counts of parents with 3,2,1 children, then lost children. At depth 18 there are 287135369 complete parents among 304279653. Still the graph's asymptotic growth factor is below 3. The old bounds on this factor follow from more.py and growth.py in the previous package.

The four-thirds bound alone does not imply a full language. For example two local readings of 34 after 00 along 21111221 satisfy both numerical inequalities at every prefix using their individual triples but disagree at the end. This is an illustration of the limitation of the inequalities alone, not a counterexample from 35's high-contact class. Moreover deleting branches preserves upper bounds on all retained histories. A quantitative control on contact losses or a stronger all-word identity is required. The previous lower bound dim_H S₃₅ > 0.980749847060 stands. Neither universal validity of the ceiling nor dimension one is asserted here.
