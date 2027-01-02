# What 35 remembers across an interruption

Exploratory Chapter 20 research. The results below use the local arithmetic, tall entrance and return arguments of the accompanying notes and the Atlas graph. None is Lean-verified. The graph inequalities can be checked independently of that interpretation. Dimension one remains open.

## 1. A path can revisit more kinds of deficits

Read digits low first. For the residual r=y−Vy use R_j=ord r_j and D_j=ord(r_j−r_(j−2)^3), with ordinary subtraction. Normalize each place by its own R₀. The formal experiment starts at [x] of order one. Assume the tall padding, steering and return conclusions of One-path-35 §1 and the ghost bounds of Deficits-35 §1.

The same visiting argument extends to formal words with finite positive prefix readings satisfying the following eventual two-step guards. On the low parity put x=R_j, y=R_(j+1), 3x≤y<6x, with both orders tripling every two steps. For a skip take e=0. For equality take e=ord(r_(j+1)−σ r_j³)−3x with cancelling sign σ, 0<e≤x. Require e to triple every two steps. Write C=4x+e/2−D_j and require D_(j+1)=D_j+2x and D_(j+2)=D_j+8x+e. Then C stays constant.

Why finite transfer extends to the tail follows from the two leading ghost terms. For the high step the adjacent term costs D_j+2x, eventually below competitors by more than e. For the low step retain the two terms together. Their multiplier on the old difference is r_j²(r_(j+1)²−r_j⁶), with order 8x+e. At equality just one of the two linear factors cancels. Higher powers of the old difference cost more since D_j−x>e eventually. In comparing the high step, the previous high has order y/3≥x, so lag two alone adds at least 8x against a target at most 7.5x−C including the error margin. For the low step lag three starts at y/3≥x and adds at least 26x against at most 13.5x−C. For the high step lag three adds at least 26x/3. Moving back two further indices divides the order by three while increasing the lag multiplier by more than nine. The finitely many early terms and Witt errors are removed by the W bounds in One-path-35. Cubing the cancelling relation triples e since both new differences exceed the required contact orders eventually. This proves the tail induction once the finite guards have transferred. The last-minimum steering move and sparse scheduling are unchanged. Hence the same path can include all such guarded formal visits repeatedly alongside the ordinary ones, subject to the inherited hypotheses.

|Formal word|Type|R₀|x at j=9|y|e|D₉|C/R₀|
|---|---|---:|---:|---:|---:|---:|---:|
|1011|Skip|12|972|3159|0|3564|27|
|101011|Skip|24|1944|7047|0|7128|27|
|101022|Tie|28|1944|5832|972|7452|405/14|
|102011|Tie|29|1944|5832|1215|7533|1701/58|

family.py checks the starting data and inequalities through slot 40, generating the later orders by induction. These are finite guard checks, not 40 directly computed coordinates.

There is a genuine limitation. At 2201000, the strict entry of 35, the ordinary constant is R₆+R₇−D₆. At zero it gives (1458+2430−2670)/10=609/5. At one in the stored even variable it gives (648+972−1068)/4=138. seedtest.py tests the guards starting at six. The capped last reading at zero is unnecessary. Substitution into a single formal word scales all finite orders equally at each place, so its normalized pair lies on the diagonal. This excludes this actual pair from that construction. Recurrence of every actual pair and representability of each separate value remain open.

## 2. The fourth trit

The baseline is R₀ through R₁₀ and D₂ through D₁₀ at both places. The target is the six orders of X+J, J−X² and J+X² divided by local R₀, for X=r₀ and J=r₁. Exclude the all-ones unit. The question is the shortest fixed-length ternary label that identifies the target given the baseline and width. Arbitrary encoders are allowed.

|Width|Words|Lower bound on largest target count|Upper bound|Trits|
|---|---:|---:|---:|---:|
|10|59048|39|80|4|
|11|177146|36|80|4|

refine.py first groups by the first four orders and first two differences capped at 540. Give any unresolved target a private label. Refine whole classes exceeding 81 possibilities using the same coordinates capped at 1550. This only uses functions of the baseline. The upper bound is conservative. Within each resulting class enumerate targets lexicographically, reserving separate codes for the unresolved words. A lookup table can use their actual targets when evaluated. The argument establishes existence without computing all the reserved outputs.

verifyclass.py selects witnesses p10-2 and p11-4 agreeing through slot seven. All target orders in these witnesses are uncapped. extcheck.py verifies the adjacent-term induction from seven through ten at both places, using the prefix lower bounds. Thus more than 27 possibilities remain within a single full class at each width. The exact maximum and a decoder using four specific coefficients remain open.

## 3. Scaling

For all 80 positive four-digit addresses, prefixing m zeros for m=3 through 9 leaves the first pair at zero constant and triples the pair at one from m to m+2 wherever both are tested. Only 38 and 73 share the joint signature of 38. The first pair is (13,12) at zero. The second-place pairs start (54,54), (81,162), (162,162), (243,486). The earlier parity argument applies to these two. The 80-address generalization is finite evidence.

Using ordinary integer multiplication by powers of 2, 5 and 7, with minimum width four, all six sequences for 38 and 73 fail the same two-step tripling test already from exponent zero to two. For example 38 goes from (5,6) to (14,18), (24,36), (45,54) respectively. These controls stay in ternary. The final second reading at 73 times 7⁸ hits the precision cap and is excluded.

## 4. After the cancellation at 1458

Use the conventions of One-path-35 §4. Keep the first k slots at 111111200 for F_k. Of the four cancelling suffixes beginning in 1, the delayed pair has B=1224 and the immediate pair B=1296. Measure excess above 54B. The delayed pair has equal digits in positions 12 and 18 of the full word, counted from one.

Replacing slots 2 onward by leading monomials restores a term at 1944. Varying the cutoff isolates slot 5, numbered from zero. Removing just its coefficient at 2916+486 restores that term on both representative branches. With the coefficient present, put

    Z = J + X⁵ + X⁶
    E = Z³ + X¹⁹,   ord E = 1044,   ord X = 54.

On the four formal tests F₉−F₅ agrees with X^(B+18) E on the delayed branch through excess 2051, and with −X^(B+39) on the immediate branch through 2159. The first mismatches occur at 2052 and 2160. This explains the two leading readings within these jets. They are 18·54+1044=2016 and 39·54=2106, with coefficients 2 and 1. actual.py recovers both readings for F₇−F₅ on all four suffixes at both actual places after rescaling.

An intervention tests why cubing matters. Add t^(342+u) to J for u=0,…,7 on one representative per branch. The delayed response first changes at 1998+3u with coefficient 1, as predicted by the cube. At u=6 it erases the term at 2016 and exposes 2022. The immediate leading reading never changes. This is a finite response law. It does not establish a general identity with the earlier conserved 72.

## 5. Memory across zeros

From the 1800 gaps at length 18 select the 1064 with final zero in position four. Orient the next sign to 1 by simultaneous reversal. index.py propagates the first five digits from independent slots with lower weights 6,36,54,81,162,243,486. marker.py tests the first surviving monomial of E₀−aX³ for E₀=J−X² and a=0,1,−1. For a double zero use E₀²+X⁵. Require the coefficient to come from the reference variable alone. The resulting excess controls the starting marker in the inherited pair calculation.

solve.py advances six sign pairs with budgets 35,108,225,400,620,875. At final reference weight d=4374 accept only a unique leading term with no error variable and excess g over 5d/2 satisfying 0<g<budget and 5g<d. The last sign must match the label. The validity of the prepared inputs, rooted expansions, sign symmetry and early destinations is conditional on the earlier local arguments. There is no independent direct replay of all 888 histories here.

|Prepared case|Examined including reversal|Recovered|
|---|---:|---:|
|weak|264|264|
|outer|32|32|
|positive|384|384|
|minus|192|192|
|R|192|16|

All 176 remaining cases in this group start with 10201 or 20201 after orientation. Both have exactly the same 44 endings. At a cut after six more signs the allowed combinations are exactly the following two Cartesian products.

|Six signs|Seven signs|
|---|---|
|111121, 111122, 112211, 112212, 121121, 121122, 122211, 122212|1211212, 2121111, 2211112, 2212112, 2222111|
|112222, 122222|2112121, 2212121|

Their indicator matrix has rank two over any field by disjoint supports. Across the entire set of length-18 gaps, audit.py computes exact rational ranks of the prefix versus suffix indicator at every cut. Peak rank drops from 34 to 26 at the middle cut. This measures the certificate's omissions. It cannot establish low rank for the true arithmetic obstruction.

next.py inserts the new transitions before determinization. All 628318 reachable subsets can reach a subset containing the tall start within four digits. Minimization leaves 11246 live states. Direct counting misses zero through 17 and then 912, 8528, 75052 at lengths 18, 19, 20. The 912 comprise 176 in the targeted group and 736 outside it. The integer graph inequalities give growth in [2.99991129757935,2.99991129757936), hence the conditional strict dimension bound above 0.99997308612. Preserving independent zeros with probability 1/3, the two-sided calculation gives more than 0.99993379110 bits per sign and joint dimension above 0.99997215122. The fixed-law interval overlaps the previous enclosure.

To reach dimension one it would suffice to obtain certified blocks of length n with 3^(n−o(n)) choices and uniform o(n) repair to a common entrance along unbounded n. Equalize repair lengths by selecting the most frequent length, costing at most a factor of one plus the maximum repair length. Concatenation then gives dimension tending to one. Low rank alone does not imply this counting condition. Even a single rectangular exclusion can remove most of a language.

## Replay

Run bash replay-new.sh from the extracted directory with Python and NumPy. The default uses stored local tables, verifies the census refinement, displays the local comparisons and checks the graph bound and ranks. ADAPT=1 reruns the slower marker search, graph construction and entropy inequalities. CENSUS=1 additionally recomputes selected source tables with C++17 and GMP. The earlier graph edges, prepared series and local lemmas are inputs. The older notes supply notation and arguments, and their historical replay instructions refer to their original archives.
