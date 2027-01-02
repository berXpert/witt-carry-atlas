# The return of 729/5 and a waiting-time criterion for 35

Exploratory Chapter 20 note. Read addresses low digit first. The measured tree is the strict survival tree inside 2201000. A certificate omission is an unresolved history. The dimension estimate assumes the earlier local arithmetic, tall entrance, reflection, admissibility of intermediate prefixes and early return lemmas. No new Lean proof or direct two-place census is asserted.

## 1. A common coefficient and a signed cube

Let x be the first series of a tall entrance, and a the first digit, identified with ±1 in the field. Write in for the initial monomial. In the six starts 1101, 1102, 2201, 2202, 1222, 2111 the odd slots after four digits satisfy

    in R_(2m+1) = −a x^(18·3^m),  m=0,1,2,3,4.

The same statement at slots 1 and 3 follows after two digits 11 or 22. For four digits, tower54.py and checktower.py trace the scalar at the first sign in slot 2m+4. Its order beats the shifted slot and the carry. At each next digit the shifted term wins strictly. The conservative bound on a carry is three times the preceding slot's minimum input rate including earlier transported rates, by weighted homogeneity. The initial rates in sixths come from the tall bounds. The first-slot orders are taken from read7. In particular slot 3 has order 54 with the same signed coefficient. For m=3,4 the same strict inequalities propagate it through three zeros to slots 4,6 with orders 486,1458. This is a finite assertion through m=4.

For the four companions the denominator is 10, so 1458/10 = 729/5. Equivalently their reading is 27·54/10. For 1222 and 2111 the denominator is 15. Using their own zero ray would instead give 1458/15. The recurrence of 729/5 is in a different measurement.

Append 001 to u in {11,22,1222,2111}. At that stop use X,J for the first slots and define D=(J−X²)²+X⁵. The following table records initial terms before and after the append.

|u|First before|Slot 3 before|D after|
|---|---|---|---|
|11|x⁵|−x¹⁸|−x⁵³|
|22|x⁵|x¹⁸|x⁵³|
|1222|−x¹⁵|−x⁵⁴|x¹⁵⁹|
|2111|−x¹⁵|x⁵⁴|−x¹⁵⁹|

independent.py checks all four rows with independent variables (commonlog). Its exclusive omitted weights above 21 enter the square above weight 36, beyond the target 159/5.  For the last two use the slot shift of Passage-704 §1. After the two zeros write B,Y for the first two series. Their initial terms are those in columns two and three. In z⁶=−X with z³ leading as B, J−X² starts with z¹⁵ and its first correction is 2B²Y. Squaring cancels X⁵ and leaves initial term B⁷Y since 4=1 in the field. signed.py independently checks all four in the formal specialization with higher inputs zero. Thus the initial D for the longer prefix is the negative cube of the shorter one in both pairs. This is a statement about the leading term only.

Both prefixes have slot ratio 18/5=54/15. The marker weight 6+3·18/5=84/5 gives excess 9/5 over 15. The 81st power therefore gives 729/5. All six oriented endings in the earlier 24 cases occur among the eighteen older endings at 11 and 22. Replaying all eighteen with the weaker precision for the longer starts gives a unique marker power 81 in every case (linked). The other twelve were already outside that omission set. The numerical agreement with the companions is the identity 27·54/10=81·(3·54/15−9). The shared odd-slot coefficient explains the numerator. The different denominators and the cancellation are essential.

## 2. The 416

Orient the first sign after position four to 1 by global reflection. The omission set is the full product of four beginnings 0100,0200,1200,2100 with the same 52 endings. Its oriented indicator matrix has rank one. The two orientations give 416.

Use the same root conventions as Passage-704, now with seven pairs. start416.py gives the scalar coefficient at weight 24 and exact marker weight (2,51/2), (0,51/2), (0,39/2), (0,39/2) respectively. Slot bounds after the two zeros are at least 9/2,3,9/2 in second, positive even rooted and positive odd rooted orders relative to the first. Thus the strong expansions of Passage-704 apply. scalar7.cpp and checkscalar7.py extend the needed scalar to pair seven, through the exclusive weights 13 for U1, 12 for later U, 19 for V. Pair seven uses exponents below 13851 within precision 14000. As before the special first 22 correction is used only for the two starts with the stronger 5,3,6 bounds.

At d=13122 the test accepts a unique pure marker or reference term with 0<5g<d and g≠d/6. The outputs are 220 admitted, 192 at g=0 and four at g=2187 (order ratio 8/3). The latter are 0100 followed by 1222112112211212 or 1222212112211212 and their reflections. Replacing 0100 with 0200 gives 2190, just three units higher. The 192 have ratio 5/2. Neither boundary is certified by this test.

build416.py checks all 638646 reachable subsets can reach a subset containing the entrance in at most four digits. The minimized graph has 11607 states. The integer growth check gives [2.99991140891761,2.99991140891762) and the conditional strict dimension bound >0.99997311991. At lengths 18,19,20 entrance omissions are 736,7632,70720 and universal omissions are 0,0,1012. The 220 removed words are exactly the predicted change in the universal set.

## 3. One extra trit for multiplication

Keep the eligibility rules and unordered factor inputs from Passage-704. At each place separately append a label to each factor's two-parameter sequence. colors.py assigns labels in descending frequency order and discards an assignment as soon as one unordered pair of labelled classes predicts two different output sequences. Within each input class labels may be renamed independently, so introduce at most one previously unused label per step. This is exhaustive up to that symmetry. Three labels work at each place. Two cannot work, already because a fixed factor 2 produces three different sequences on one input class (20,29,3 at zero and 5,8,11 at one). The following are sufficient tables with all unlisted eligible factors labelled zero.

|Place|Label 1|Label 2|
|---|---|---|
|0|3,7,9,10,14,16,27,28,30|11,29,40|
|1|8,12,16,25,28,29,30,31,32,33,39|11|

For 8 versus 35 alone one parity bit works. The trit solves all 48 or 31 qualifying products respectively. This is a sample-specific encoding. It need not generalize or be shared between places.

## 4. Lookahead

The cost416 file gives integer bounds for disjoint input blocks revealed before each output decision. At k=1,…,7, the edits per million rounded to three decimals are 33.674, 31.554, 30.949, 30.400, 30.186, 30.066, 29.981. For k≥5 the scale in ahead.py is 10^11. Using the largest possible 7-digit cost plus the 10-unit bias bound leaves the sums inside signed 64 bits. Longer lookahead improves each of these measurements. Monotonicity for all k is not assumed.

## 5. A waiting-time criterion

At the common entrance let T be the first digit index at which a uniform independent ternary stream leaves the certificate. Let L_n be the admitted length-n prefixes, including the empty prefix at n=0. Then

    E T = Σ_(n≥0) |L_n| / 3^n.

Suppose every certified prefix can continue back to the entrance in at most four digits and the entrance permits padding by zero. For any fixed n, append a chosen return padded to four digits to each accepted word. These distinct blocks can be freely concatenated. Writing D for the dimension of the strict set, we get |L_n| ≤ 3^((n+4)D). If D<1 this gives the same finite ceiling for every such certificate,

    E T ≤ Σ min(1, 3^(4D−n(1−D))) ≤ 3^(4D)/(1−3^(D−1)).

Consequently unbounded mean waits imply D=1. Even a lower bound c/(n+1) on survival probability through increasing horizons on corresponding certificates would suffice, with the same c>0. A positive fraction surviving forever is unnecessary.

For the correction interpretation truncate at N. Copy input until the first rejection or N copied digits. At a rejection consume the rejected digit as the first of four return symbols, ignoring the next three inputs. At the horizon consume four new inputs for the return. The resulting independent cycles have mean length 4+E min(T−1,N) with at most four corrections each. The long-run correction density is at most 4/(4+E min(T−1,N)). Thus the waiting-time condition supplies the causal policies required by Passage-704. It is sufficient and may be stronger than needed.

For a deterministic graph with missing transitions deleted let A count digits to successors. delay.py proposes an integer vector t. With r=3t−At strictly positive, the expectation vector lies between 3t/max r and 3t/min r by the nonnegative geometric series for A/3 (strict contraction in the t-weighted norm). The eight measured entrance means are in delays. They rise from 33714.33627 to 33884.93402. The newest step gains about 3.040 digits. The measured values give no proof of divergence. In particular the current 1012 universally omitted words imply a finite mean by testing disjoint blocks of length 20. A growing family of certificates or a direct arithmetic return tree is required.

## Reproduction

Run bash run416.sh with Python and NumPy. DEEP=1 regenerates the seventh scalar, symbolic sign tests, graph, census and costs with C++17 and GMP. The earlier notes and sources are bundled. The default verifies stored tests and growth, including the historical wait comparisons. These are exploratory checks and the infinite arithmetic waiting-time estimate remains open.
