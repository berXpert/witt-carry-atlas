# How 87 reaches 35, and what a failure costs

Chapter 20 exploratory research. Words are low trit first. The mathematical arguments here assume the Atlas [local arithmetic](https://github.com/berXpert/witt-carry-atlas/blob/main/research/chapter20/tree/astra-zero-memory/arithmetic.md), [coupled calculations](https://github.com/berXpert/witt-carry-atlas/blob/main/research/chapter20/tree/astra-zero-memory/coupled.md), [continuation estimates](https://github.com/berXpert/witt-carry-atlas/blob/main/research/chapter20/tree/astra-zero-memory/continuation.md) and earlier bundled hypotheses. They have not been formalized in Lean. The conditional graph bound is separate from the formal signed-family theorem and from ordinary deficits at place zero.

## 1. Three products and an all-scale argument

For each k≥0 take the minimal address of 2·3^k times the factor at left. Append 000, then m≥0 additional zeros. At place zero I obtain the following ordinary tail constants, normalized by the first order.

| Factor | Low-first address before padding | a | C(m) |
|---|---|---|---|
|23|0^k 1021|3/2|(243/2)·3^m−21−12m|
|87|0^(k+1) 1102|9/5|(729/5)·3^m−24−12m|
|89|0^k 12102|2|162·3^m−24−12m|

Here a is the order of the second coordinate divided by the first just before padding. So **87 enters the measured family of 35 after doubling**. Its own measured class is different. The identity 174=3·58 is the address mechanism. The initial 11 in 1102 creates a tied order 5, then the zero preserves it. The last sign 2 squares that leading scale to 10, and the shifted second coordinate has order 18. This is where 9/5 comes from. The later zeros transport it by powers of three. The coefficient 729/5 is 81 times that ratio. Nothing in this argument identifies the full futures at every continuation.

### Establishing the three starting ratios

Use the convention of arithmetic.md §§1–4. At place zero the empty state has first order one and slots j≥1 of order at least min(L_j,3^j) by the [seed bounds](https://github.com/berXpert/witt-carry-atlas/blob/main/research/chapter20/notes/Witt-neighborhoods.md). Here L_{2i}=2·3^i and L_{2i+1}=4·3^i. One zero preserves order one. The odd slot one has order at least five by the slot-one formula, and in fact 10 by the finite initial check. Higher odd roots cost at least six by shift and carry; positive even roots cost at least three. Thus we have strict Z. Every additional initial zero preserves strict Z. Its first sign gives T with label the sign and discrepancy ratio 5/2 by column j=0. This applies also under sign reflection.

* 1102 gives the tie, G with e=5/2, then §4 gives a=9/(2e). The first orders are 2,5,5,10. The common even spread at the endpoint is ≥(15/2)/5=3/2 in new units.
* 1021 begins with 1 then 02. This is a return with label 2. The last 1 is nontied, giving the orders 2,2,4,8 and final ratio 3/2. In particular the first positive even root differs from the first series by order ≥3/2 since the incoming R odd spread is ≥3 and ε₁=0.
* 12102 begins with 1 then pair 21 of new label 2. Exit 02 gives label 2 with ratio 2 and spread at least 3/2. The orders are 2,4,6,6,12.

For the cases without any initial zero use the stored finite guards for 46,178 and 58 in the previous bundle. The 1102 calculation applies also to 1101, 2201 and 2202 since the first sign can be reflected and the last sign is arbitrary at this G. Thus the stability under adding low zeros holds for the four measured place-zero classes of 31,35,58,62 individually, given the same hypotheses.

### Why three padding zeros suffice

The following gives details so that the transfer from a single ratio to the whole zero ray can be audited. It uses the hypotheses on the tail and the spreads above. A ratio alone would not imply this for arbitrary inputs.

Write R_i=ord r_i and D_i=ord(r_i−r_{i−2}³), normalized by the last first order. By the common leading roots in these three exits R_{2j}=3^j, R_{2j+1}=a·3^j, and D₂≥9/2. For the Witt difference W of Deficits-35 §1, the initial floors implemented by floorw remain lower bounds after any number of leading zeros: the initial closed vector is nondecreasing and bounded by the closed zero-scalar floors at order one. Therefore the bare-word estimates require just three finite calculations.

raytest184.py bounds D₃ through D₉ by the minimum of the ghost competitors in Deficits-35 §1, also using D_i≥R_i. For each of the first two padding zeros use E_j=r′_j−r_{j+1}. With b₀=R₁−1 a lower bound for its order is recursively

    e_j=min(3^j+b₀, min_{1≤i<j} e_i+(3^(j−i)−1) min(R_{i+1},e_i)).

This comes from the integral-lift calculation in Fifth-trit-35 §3. Whenever the scalar term wins strictly it is exact. In the order updates here any winning carry uses this case. For the discrepancy at j≥3 take the minimum of D_{j+1}, e_j and 3e_{j−2}. After two zeros the orders through slot seven are

    1, 1+b, 9, 9a, 27, 27a, 81, 81a,    b=min(4,3a−1).

The crucial contact r₄=X²⁷+terms above 27+b follows directly by tracing bare r₆ back through D₆,3D₄,9D₂ and both intervening carries (at slots 5 and 4 respectively). Replacing the original first coordinate by the current one costs at least 27a. Similarly the corresponding bare r₈ agrees beyond 87 with the 81st power via D₈,3D₆,9D₄,27D₂. Carries at slots 7,6,5 during the three zeros are above 87.

At the third zero apply the critical-slot calculation of Fifth-trit-35 and Zero-rays-35 at h=4. The linear and quadratic scalar contributions cancel against the adjacent linear contribution. The surviving quadratic carry gives ord E₄=81+2b. The old D₇ and the new slot-six carry both exceed 243+6b by the rational checks. Thus D′₆=243+6b from E₄³. The new orders through six are 1,3+b,9+b,27,27a,81,81a. The new seventh order is 243 by shift. Hence C=81a−6b. The ordinary tail inequalities are checked through 42, followed by the same geometric domination as Deficits-35 §1. The slot-five contact beyond 87 verified above supplies the h=5 zero-ray entrance of Zero-rays-35. Its induction gives C(m)=81a·3^m−6b−12m.

## 2. What recurrence would prove

Start in the strict opening 2201000. Call a first failure genuine only when the arithmetic comparison first fails. At each n mark masks that admit such an assignment. By the prescribed-mask theorem every mask admits surviving prefixes of every length.

**A finite-cover limitation.** A regular upper cover with a reachable dead state would prove an absolutely safe cylinder. Choose a mask reaching the dead state, then a surviving sign filling. No continuation can have its first failure, as every future mask remains outside the cover. Conversely, the lack of any absolutely safe cylinder forces every mask to have some extension witnessing a first failure. Any regular upper cover in that situation must have exponential growth two. Indeed a deterministic automaton with no reachable dead state has a uniform bound on the distance to acceptance from every reachable state. This condition is stronger than the zero-measure obstruction from Masks-89.md. A safe signed cylinder by itself need not protect all the other fillings of its mask.

There is a concrete negative control. The new finite certificate admits a surviving filling for each mask by inclusion of the older graph, yet admits no complete ternary subtree because of a universally omitted length-20 word. Its first-rejection masks can therefore be completed from every prefix in at most 20 further steps. Projecting this certificate alone cannot prove a strict mask entropy gap.

### A weaker sufficient condition for dimension one

Choose an ordinary random mask (zero probability 1/3). At each sign retain precisely the choices extending infinitely along that fixed mask, and choose uniformly among them. Such a filling exists by finite branching. Extendibility is measurable by intersection of the finite-horizon tests. Call a sign forced if only one choice remains. Let f_n count forced choices made through length n on this sampled path.

**Proposition.** If limsup f_n/n≤δ on a set of positive joint probability, the dimension is at least 1−δ log₃2. In particular sublinear forced choices suffice for dimension one, even if infinitely many failures are encountered.

Proof. Restrict to a positive mass subset on which f_n≤(δ+ε)n for every n beyond a common threshold. A word with s signs specifies a mask prefix of probability 2^s/3^n. For each compatible infinite mask its path prefix has probability at most 2^(−s+(δ+ε)n) when it meets the restriction. Integrate and normalize the restricted measure. The cylinder bound gives the result on letting ε decrease to zero.

For the discarded sibling at each forced choice, finite branching gives a finite earliest depth when its entire subtree has died along this mask. At least one filling has a genuine first failure there. Call the distance from choice to this depth the delay. If first-failure depths have zero density along a mask, then choices with delay at most any fixed L have zero density too, since each depth covers at most L+1 prior positions. It now suffices to show that the upper density of forced choices with delay exceeding L tends to zero as L increases, on a positive-probability set where the first condition holds. This is a concrete alternative to finding a perfectly safe cylinder. Neither hypothesis has yet been proved for 35.

### Finite test of the delay

gate184.py examines all masks at horizon 20 for the graph. It merges rejected sign siblings, with the later rejection time becoming the death time of their parent. This finds 388 affected masks and 59,124 maximal dead sign prefixes across those masks. Counts by delay are 58,524 immediate, 16 at one digit, 80 at two, and 504 at four. Together their cylinders account for all 69,820 rejected words. These counts describe finite graph decisions, not the infinite arithmetic distribution. Even at depth 20 the step where a rejection is observed can differ from the decision it invalidates.

## 3. A recurrence for the signed family

For the formal input [x] take w_n and its alternative seeds as in Signed-family and Masks-89. After w_n001 use D_n=(J−X²)²+X⁵. Let Δ_n be the first exponent of D_n+D_{n−1}³ minus 53·3^n. Here is a research proof, using the rooted pair formulas, of

    Δ_(n+4)=9 Δ_n  for n≥6.

For the two itineraries the four starting offsets also give Δ_(n+2)=3Δ_n from n=6 onward. The 12th and 13th predictions 972 and 486 follow by this reduction; they are not full integral replays at those two lengths.

### Terms just beyond the endpoint

At the odd stop before a terminal tie, put t=x^q with q=3^n. Write X=U₀ and B_i=(V_i−bU_i²)/t⁵ in rooted notation. B=B₀ at that stop is the normalized tied coordinate. Use the same notation at intermediate pair boundaries, updating t to t³ at each pair. On these itineraries h=b−a is either zero or the two signs a,c agree. At every such boundary after at least two pairs,

    U_i=−t²+O(t^(2+2/3)),   U_i−X=O(t^(10/3)),   B_i−B=O(t^(1/3)).

For detail, initially U_i=−t²+ε_i t³+O(t^(10/3)) and V_i=t⁴+t⁵+O(t⁶) with ε_i constant beyond index one. Thus U differences within the tail i≥2 cost 10/3 and B differences there cost 1/3. At every pair the low expansions give, in old units,

    U′_i=U_(i+1)³+M+O(t¹²),  M=aX⁴+X⁵−cH²,  H=hX²+t⁵B,
    V′_i=V_(i+1)³−aX⁶+O(t¹⁶).

The even correction M starts at order at least 8, so the leading bound is preserved. In a range with the stronger spreads, the shifted even differences cube. For the discrepancy difference, the term involving U_(i+1)⁶ changes at order at least 16, the B differences cube at the same precision, and the common M crossed with the even differences costs at least 18. Dividing by t¹⁵ gives the B spread in new units. The range therefore extends one index to the left at each step. B stays bounded by the signed-family pair lemma, since the order-8 correction vanishes when h is nonzero.

Now compare index zero with the shifted index one. In V′−h(U′)² the term a(U₁⁶−X⁶) costs at least 16. For h=0 we get B′=B³+O(t). For h≠0, M=chX²t⁵B+O(t¹⁰), and the cross term contributes cU₁³X²B after division by t¹⁰, that is c(U₁³X²/t¹⁰)B. This is −cB+O(t^(2/3)). Consequently

    B′=B³−cB+O(t^(2/3))    (h nonzero).

At an even stop b=1 the pair 11 ties. The next pair 22 returns to b=1. Together they act by K(B)=B⁹+B³ modulo x^q. Two such blocks act by K²(B) modulo x^(3q) since K at least triples the order of an error. The odd terminal pair 22 on its own acts by S(B)=B³+B modulo x^(2q/3). The additive polynomials K and S commute. Comparing S after two blocks with two blocks applied to the old odd terminal value therefore gives, in both parities,

    B_(n+4) = K²(B_n) mod x^(3^n).

Here B_n denotes the index-zero value for itinerary n, and K² is composition. In the odd case the preceding even precision is q=3^(n−1), so the propagated errors cost at least min(3q,9·2q/3)=3q.

By First-failures §F10, D_n/t⁵³=−B_n⁷+O(t). The leading coefficients of B_n and −B_(n−1)³ agree and are units. The seventh power preserves the order of their difference since 7 is a unit in characteristic three. Thus below 3^n the offset is ord(B_n+B_(n−1)³). By additivity and commutation with cubing the next four-step difference is K² of this one modulo x^(3^n). Since K²(z)=z⁸¹−z²⁷+z⁹, the offset multiplies by nine provided 9Δ_n<3^n. This guard improves by a factor nine at the next application.

The four base checks are (36,18,108,54) and (54,18,162,54). They all meet the guard, and in each list the last two are triple the first two. This proves the stated recurrence. The amplitude change is confined to the even subsequence of this comparison. signed184.py uses truncated tied series from integral ghosts, takes the unique local seventh root of the negative normalized readout and checks the congruence against available overlapping windows. It also prints the extrapolations separately. The proof does not assert the recurrence for arbitrary signed returns.

## 4. Adding the first derivative

In the height bound of Masks-89 §3 retain three projective first-order jets in addition to the independent endpoint and the label. They describe the reduced pair at z=1, z=−1 and at infinity, with the latter represented by z^(−d)p(z) in variable 1/z. In a chart normalize the first invertible component to one. Four lines with three derivatives give twelve choices per jet.

At a finite point multiply the jet by the linear matrix M and differentiate by the product rule. If the constant vanishes, the simple determinant zero guarantees a nonzero derivative. Division by the linear factor makes this derivative the new line. Leave its new derivative unrestricted. At infinity multiply by vf+uI with u=1/z and apply the same rule. Scalar units do not alter projective jets. The independently propagated endpoint is still forbidden to vanish. The old degree increments and telescoping proof therefore apply.

The resulting 20,736-state relaxation at weight 56/100 has pair growth below 2.8831. The floating iteration proposes a vector; the final row comparisons are integer inequalities. All entries are at most 10⁹ and at most four contributions of weight numerator 10⁴ are summed before scaling by 10⁴, within signed 64-bit range. The earlier lower bound and a rational logarithm check now give

    0.37298 < signed exponent < 0.481911.

In particular it is below one half for this return model. This gives no upper bound on all genuine failure histories.

## 5. The eight masks

The old 184 omissions split by final sign-run length into 8 at length five, 64 at six, 72 at two and 40 at ten. Here are the first two repairs. They use the original arithmetic.md units, with low-first words and state numbers in states. The generator checks all paths and reflects the orientation. As in the previous rounds the terminal tie followed by either sign completes a pair of label zero, and 00 gives contact.

### The eight five-sign words

In the orientation of add184.py the old flag at state 294 is (0,top), so 15/4<κ<4. The next return has β=−1. Write Y for the old first series. As in coupled.md §1,

    X=Y²+O(3),  H=Y⁷+Y⁴Δ+O(8),  ord Δ=κ.

After G1106 and 1,d the first two coordinates are R=X⁹−X¹²+O_Y(27), J=−H⁶+O_Y(54). For R use P₁=X³−X⁴+O_X(9/2) from arithmetic §4. Its cube supplies the term at 12, while H⁴ has X-order 14. This sharper term is necessary.

The next pair 12 or 21 has nonzero label b, with bℓ=1. Its discrepancy up through the first surviving order is J³+R⁷+cR⁵J where c is the second sign; the remaining terms in (3) cost at least 135 in Y. Leading terms at 126 cancel. At relative 6 the coefficient is −1−c. For c=1 this gives order 132. For c=−1 the next term from H¹⁸ has relative order 9(κ−3) between 27/4 and 9 with nonzero multiplier. The correction from H⁶ in R⁵J has relative cost at least 6+3(κ−3), strictly later. Frobenius in X⁹ and X¹² leaves no intervening term in R⁷. Thus both orders are common. Direct values at place zero are 42,240 or 42,930.

### The 64 six-sign words

States 15 and 114 supply plus starts. Apply continuation.md §5 to 12211 or its reflection, then tie, zero, c,d, zero and 1. Here c equals the oriented square-root sign ζ. In the notation of that section the Y-unit gap γ=ord(θ+1) is 1/9 or 10/81, because the coefficient at x cancels only if the coefficient at x^(10/9) is nonzero. The T at 926 has first coordinate A=−Y²+O(8/3), discrepancy θY⁵+O(17/3), even difference U₂−U₁=Y³+O(10/3), and odd spread ≥6 by the same exit calculations as coupled.md.

For pair 11 or 12 the new label vanishes. By (2) the output R=−Y⁶+O(8), J=θ³Y¹⁵+O(17) and K−R³=Y²⁷+O(30). Indeed the first pair shifts and cubes the entering even difference, then cubing again gives the K difference. The odd spread is ≥18. For pair 22 the label is 1 and ℓ=0. In the discrepancy retain the even error term, giving

    J³ − R⁵J + R³(K−R³) + O_Y(48)
      = Y⁴⁵(θ⁹+θ³−1) + O_Y(47).

Here the correction from (K−R³) costs exactly 45 before cancellation. The parentheses have order 3γ since θ begins at −1. Thus the terminal tie has common order 45+3γ. Two direct controls at place zero give 147,000 and 146,880. These controls do not exhaust the 64.

### Graph and independent replay

The rebuilt graph has 645,232 reachable subsets, return distance ≤5 and 11,989 minimized states. Integer vector comparisons give [2.99991141665561,2.99991141665562), hence the conditional strict lower bound **>0.99997312225**. The set difference at length 20 is checked exactly. The 112 remaining universal omissions occupy five masks. No arithmetic failure is inferred.

direct184.cpp starts from the original two local ghosts in long.cpp, with no graph or path labels as inputs. It checks the first nonzero coefficient in every distinct continuation prefix after 2201000. At place one use the even variable, so the required equality on stored orders is 2D=5E. confirm184.py compares the two complete tables per selected set, including positivity and exact prefix coverage. The prior 88 words use precision 132000 and 53000 respectively. The new eight use 47000 and 19000. Two six-sign controls use 154000 and 63000. Counts are per trie, with overlaps between the three runs possible. These finite readings do not directly check the later contact continuations or provide a Lean proof.

## Replay and research queue

Run bash run184.sh in the extracted directory with Python and NumPy. DEEP=1 also runs integral ghost computations with C++17 and GMP and regenerates the large graph. The prior bundle is included for definitions and prerequisites.

1. Check whether other first-order ratios enter the same three-zero formula, and isolate the boundary a=5/3 where the second zero can tie.
2. Seek a direct upper bound on long delays for forced signs. Track viable siblings separately from the first visible failure.
3. Resolve the 72 two-sign and 40 ten-sign omissions, and expand the six-sign replay.
4. Characterize the seed changes leaving one of the two signed amplitudes invariant.
5. Retain second derivatives at singular evaluations and compare the resulting upper bound with the finite-degree lower bounds.
