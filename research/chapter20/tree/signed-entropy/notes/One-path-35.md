# One path through the deficits of 35

Chapter 20 exploratory research. The two all-depth arguments here are proposed mathematical proofs. Their use for 35 depends on the inherited local arithmetic and the earlier computer-assisted results supplied with this replay. There is no Lean verification of this note. Dimension one remains open.

## 1. What one path can visit

Write r=y−Vy, R_j=ord r_j and D_j=ord(r_j−r_(j−2)³), where the latter subtraction is ordinary. A digit a sends r to Sr+D_a(r₀) with scalar as in Eleven-35. Use the strict entry 2201000 and the tall return condition of Hierarchy-35. Compare both places in their own first-order units. A formal word starts from [x] with ord x=1. We require finite positive first readings at every prefix.

**Transfer and recurrence claim.** One strict path can visit, infinitely often, every ordinary deficit of a formal word whose orders eventually satisfy

    R_j < R_(j+1) < 3R_j,    R_(j+2)=3R_j,
    D_j=R_j+R_(j+1)−C.

Its normalized deficit is C/R₀. This includes all the ordinary examples 9,12,81/5,27/2,11 and 6·3^n−12(n−1) for n≥2. The path may also be required to visit every one of the earlier 228 eleven stems. The set satisfying these requirements retains the lower bound in §5. This statement does not classify all deficits of arbitrary actual states. In particular, a deficit specific to a nonformal initial history or a different tail law needs a separate transfer argument.

### From the formal calculation to arbitrary tall entries

Fix one finite word. Pad a tall input by N zeros. In units of its first order the positive slot costs are at least 2j+4+2N by the four zero inequalities of Hierarchy-35 §4. Thus the residual agrees to arbitrary prescribed finite order with [X] for X the updated first series. All subsequent coordinates are integral polynomials in finitely many slots. Substitution therefore transfers any finite collection of finite readings, including the whole word's prefix orders.

To justify the infinite tail, use W_j for a lower bound on the order of slot j of (1−3V)r, not of the ordinary difference. After padding it is at least 3^min(j−1,floor((j+N)/2)) at positive indices as in Coefficients-35. For any fixed B, by choosing N and a starting index large enough, the resulting W_j exceeds B·3^(j/2) at every later index. This remains true after the fixed word. A shift only helps, every sign scalar has costs growing at least on the scale 3^(2j/3) by Eleven-35 §I, and a zero has finitely supported raw costs. Closure under earlier carries takes the minimum of 3^(j−i) times the raw costs at i≤j. Late indices preserve the inequality. Finitely many early positive costs eventually dominate too. All these choices can be made uniformly in the tall input.

Now take B larger than the eventual upper bound for (R_j+R_(j+1)+|C|)/3^(j/2). For sufficiently large j the normalized ghost calculation in Deficits-35 §1 gives the following competitors for the new ordinary difference. Each Witt term at i costs at least 3^(j−i) W_i. A previous difference at i≥2 costs at least

    D_i+(3^(j−i)−1) min(R_i,3R_(i−2)).

The finitely many early terms eventually cost more than the target, using a positive lower bound even for a zero series. In the eventual range the adjacent term has cost D_(j−1)+2R_(j−1), exactly the target. Its leading coefficient is nonzero since D_(j−1)>R_(j−1). For lag two the margin is 6R_i−2R_(i+1)>0. For larger lag l the target sum R_j+R_(j+1) is 3^floor(l/2) times either R_i+R_(i+1) or R_(i+1)+3R_i, so 3^l R_i+R_(i+1) exceeds it. No equality is possible. As the resulting D_j exceeds 3R_(j−2), it also forces the next R_j. Choose the finite transfer window through the start of this induction. This argument only needs lower bounds for any infinite early orders. It proves transfer of the same entire eventual deficit at both places.

### How to leave a visit

The residual tail at every finite stage has a lower bound c·3^(j/2) for some c>0 by the scalar bounds, shift and carry closure. In the formal endpoint pick the **last index i attaining the global minimum order m**. If i>0, append a sign. The new first coordinate is J−aX². At least one sign gives a nonzero series. At degree m all sign scalar terms have order at least 2m and all carries at least 3m. Hence the last minimum moves exactly one slot left. After i signs the first slot is the unique minimum. The entire finite steering sequence and the fact of a unique minimum transfer by the same padding argument. One can include all slots through order m because the input agreement is uniform over the slots.

Now append zeros. The first order stays m. The positive orders grow past every fixed precision. Explicitly choose a small ε>0 with p_j≥m+εj for all positive j. The four zero estimates then give p_j≥m+ε(j+n) after n zeros, taking ε≤m. To see the simultaneous tall tail bound, plain carry closure also gives p_j≥min(3^j m,c·3^((j+n)/2)) for a sufficiently small c, by induction under shifting. For all sufficiently large j and n this exceeds the tall bounds. The linear estimate handles the remaining finite indices. This yields a finite return cost depending only on the word. No claim of a common bounded cost over all words is needed.

### Scheduling infinitely many visits

Enumerate the formal words in the claim with repetitions, for example by successive finite initial lists. Let b_k bound the preparation, visit and return cost at stage k, including graph repair. Insert a free graph block of length at least k²(1+b_k) before each such stage. The cumulative forced fraction tends to zero at all prefix lengths. Each free prefix of length l has conditional probability at most Aλ^(−l) for fixed A, by the positive graph vector in §5. The number of blocks is sublinear too, so the cylinder estimate gives dimension at least log₃λ. The scheduling argument is existential. It does not require an algorithm for recognizing every eventually ordinary word.

## 2. Decoder widths eight and nine

Fix the first eleven R readings and nine ordinary D readings at both places. The target is the triple of normalized orders of X+J, J−X², J+X² at each place. Exclude the single unit at one. The maximum number of distinct targets in an exact measured class is between 23 and 25 at width eight and between 13 and 26 at width nine. In either case the minimum fixed-length supplementary label has exactly three trits, since nine possibilities are insufficient and 27 suffice. The exact class maxima remain undetermined.

large.py obtains an upper bound by coarsening to the first four coordinates and first two differences capped at 640. One unresolved target at width nine receives a private label, which cannot underestimate the count. For the two classes exceeding 27, maxima.py refines using capped orders and differences through slot seven on all their members. Every such split is a function of the full baseline. Separate high-precision witnesses through slot ten give the lower bounds without hitting the cap. These minima allow arbitrary labels, not necessarily three raw polynomial coefficients.

## 3. The alternating families 3^m·38 and 3^m·73

The words are 0^m a0ss, s=−a in the sign field. The first place has (R₀,R₁,R₄,R₅)=(13,12,108,108) for all m≥0. At the second place use stored orders in t, the even variable of raw order two. For m≥3 put d=3^(floor(m/2)+1). The proposed all-depth law is

    odd m     (6d,6d,54d,54d)
    even m    (3d,6d,27d,54d).

At m=1,2 the stored initial pairs are (18,18),(27,72). Thus the slot-four equality test gives infinitely many simultaneous ties. This is a statement about a specified pair of slots, not a classification of the entire discrepancy tails.

### At zero

For m=0,1 use s0. At m=2 the positive slot orders begin 15,27,36,54,108,162. The lower bounds 15,23,36,54,108 and 109 thereafter persist by the four zero inequalities. The far tail at m=2 follows from elementary scalar costs and shift as in Deficits-35. local.py performs polynomial Witt inversion with independent variables through weight 108. All slots of weight above 108 may be dropped. For either word the four claimed leading terms are single nonzero powers of the first series.

### The first series at one

Let y_n be the first series after n zeros at one, so the suffix before a0ss has Witt coordinates y_m,y_(m+1),…. For odd n=2l−1≥3 let D=3^l. Then

    y_n = t^D − t^(4D/3) + terms of higher order.

For even n=2l≥4 the leading term is t^(3D). Here are details of the induction. The normalized ghost for n≥1 after removing the initial coordinate 1−t has coefficient at t^k

    H_n(k) = [prod_(i<k)(1−Q/i) − prod_(i<2k)(1−3Q/i)] / k,   Q=3^n,

with i positive. This follows by expanding the centered ghost in long.cpp, using the lift −1 for 1/2 modulo three before taking the large power. Subtract the earlier y_j^(3^(n−j))/3^(n−j) for 1≤j<n before reduction. Lifts of earlier coordinates may be chosen coefficientwise.

For odd n through 4D/3 the earlier powers are absent by their orders, using y₁,y₂ of orders 3,12. For k<D the product differences vanish modulo three after division, since the first factors' deviations have valuation at least l and the second at least l, while v₃(k)≤l−1. At k=D the first product's two possible order-l contributions from D/3 and 2D/3 cancel modulo the next power. The second contributes through i=D, giving +1. For D<k≤4D/3 only k=4D/3 can have valuation l−1, and i=D in the first product gives −1. Higher products do not contribute.

For even n through 3D, only the preceding cube at degree 3D contributes, with normalized coefficient 1/3. Below 3D the only potential exceptional k are D and 2D. At D both products are sufficiently close to one. At 2D the first index D cancels the second index 3D. At 3D the second product contributes +1/3 from 3D and the first contributes −1/2 from D,2D. Other possible second-product terms from D,2D,4D,5D sum to zero modulo three after division. Quadratic errors have valuation at least 2l−(l+1)≥1. Removing 1/3 leaves −1/2≡1. This proves the two assertions.

### From those series to the reading after four digits

Write T=t^d. Use powers of T as order units. For odd m the residual r=y−Vy has odd slots 2i+1 leading −T^(3^i) and even slots 2i with i≥1 strictly above 3^i. For even m the positive even slots lead with −T^(3^(i−1)) and the odd slots lie strictly above 3^i. In both cases r₀ leads with T. Indeed subtract adjacent coordinates using the two y formulas. A carry from the preceding unequal pair has strictly greater cost than three times its cheaper input, since it must use both. Earlier pairs have the additional powers of three from homogeneity. For odd m one also has ord(r₃−r₁³)>4, from the second term of the odd y expansion. The carry into slot three costs at least nine here.

Apply a and zero. With X now the first series, the even-m case has X leading −T, positive even slots leading −T^(3^i) and odd slots strictly above 3^(i+1). The odd-m case has X leading −T, odd slots leading −T^(3^(i+1)), positive even slots strictly above 3^(i+1), and ord(J−X³)>4. To check this, at a the shifted slots alternate between the exact leading powers and the strict bounds. The scalar costs are 2·3^i,4·3^i. The next zero shifts again and adds only the first scalar. In the even-m case the first reading just after a is strictly above one, and in the odd-m case the second slot just after a lies strictly above three. Thus the zero carries also obey the strict bounds. In the odd-m case the first sign changes the shifted third-slot comparison only above four, and the zero's first odd carry costs more than five.

For even m the first s now gives even slots leading −s T^(2·3^i) and odd slots leading −T^(3·3^i). The second s gives even slots leading −T^(3·3^i) and odd slots leading −s T^(6·3^i). The comparisons are strict at each winning slot. For odd m let U=J−sX² after the first s. Its slot one is sX⁴+X⁵ up to terms above six. Its slots five and six are sX³⁶+X⁴⁵ through 54 and −sX⁵⁴ through 54. These follow from the scalar coefficients in coeffs. The shifted slots one, five and six cost respectively above 9, above 81 and at least 81. The preceding even slot in each odd carry has one scalar of weight 2·3^i and a shifted slot of weight 3·3^i, so the mixed carry exceeds 6·3^i. Earlier slots are more expensive. At the second s, the first coordinate is −sX⁶ through six, by ord(J−X³)>4, and the second leads with −sX⁶ from the shifted slot two. For slot four add −sU¹⁸+U²⁷ to the preceding slot five through 54. The terms at 36 and 45 cancel, leaving sX⁵⁴. Slot five leads with −sX⁵⁴ from the shifted slot six. In slot four the preceding shifted input has order 18 and its scalar partner 24, giving mixed cost above 54. This proves the asserted orders. The relevant coefficients are independently tabulated by sca.cpp.

## 4. Two additions at the same threshold

For the eight formal histories in Deficits-35 §4, let F_k retain k consecutive coordinates after 111111200. Measure excess above 54B. The first terms of F₆−F₅ and F₇−F₆ both occur at 1458 in every history. Their coefficients are (2,1) on the four words whose remaining suffix starts with 1, and (1,1) on the four starting with 2. Neither of the next two increments changes any coefficient through the tested 2150 above the leading reading. The former four therefore cancel at 1458 while the latter four add. Among the cancelled cases the immediate pair first differs from F₅ at 2106 and the delayed pair at 2016. The difference is 90. The appearance of 2016=1944+72 alone does not identify this correction with the old invariant.

As a control, replacing each added slot in positions two through five by only its leading monomial and reversing the sign of that monomial reverses the first response coefficient in all eight histories at each slot. These are finite formal calculations. No general threshold recurrence is assumed.

## 5. Adaptive coefficient calculations on 35

Start from column.npy. Of the 1948 unresolved histories of length 18 exactly 148 contain signs alone. Fold by global sign reversal. On the 74 representatives use the inherited tall start and eight sign pairs. All earlier prefixes already pass. After each pair with label β and signs a,c, put H=J−aX². In the inherited rooted-coordinate calculation the next even and odd slots receive the cubed following slots plus aX⁴+X⁵−cH² and −aX⁶+cH⁴ respectively, with the extra X⁹ at positive rooted index and the refined first-pair correction as in g/pair_jets.py. The arithmetic guards and the validity of these truncation formulas are inherited, not independently reproved here.

In thirds of the reference order the final first order is d=6·3⁸=39366. Increase the exclusive precision budget through 1,12,60,240,900,3000 and at most floor(d/5)+1. Fresh error variables mark discarded terms. Accept only a unique nonzero leading reference monomial with no error variable in the final discrepancy, at excess g above 5d/2 strictly below the budget and with 0<5g<d. The label must equal the final digit. Thus the tied reading has relative order 5/2+g/d strictly between 5/2 and 27/10. The four-pair spread condition for the early guard is satisfied. This is the same early test as the prior sign-run proof. The observed g range is 243 to 4374. The last four histories need the largest budget tier.

gain.py adds the early destinations at the 17-digit prefixes before determinization. There are 618286 reachable subsets, each able to reach one containing the original entry within four digits. The minimized graph has 11024 live states. All 1800 remaining gaps at length 18 contain a zero. The positive-vector growth interval is [2.99991100905884,2.99991100905885), giving the conditional bound above 0.99997299858. The independent-zero calculation has 691 live zero destinations and lower bounds 0.99993358198 bits per sign and 0.99997206326 in joint dimension. These latter intervals overlap earlier enclosures.

The visits of §1 can be forced at zero asymptotic cost. This does not establish zero loss during the free parts. A sufficient remaining estimate is a sequence of certified languages admitting 3^(n−o(n)) words at unbounded n with o(n) uniform repair cost.

## Reproduction

Run bash replay.sh with Python and NumPy. ADAPT=1 reruns the symbolic search, full graph and entropy inequalities. CENSUS=1 regenerates the larger local controls with C++17 and GMP. Earlier graph states, formal source jets, and arithmetic arguments are inputs. Earlier notes are included for context, with their historical reproduction instructions applying to their own archives.
