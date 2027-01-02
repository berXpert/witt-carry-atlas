# Is eleven a property of 35?

Exploratory Chapter 20 research. The finite comparisons and graph tests are executable. The infinite statements are computer-assisted mathematical arguments subject to review of the bounds and of the inherited local arithmetic. No Lean verification or proof of dimension one is claimed. The accompanying archive includes the earlier Eleven-35 and Eight-35 notes for conventions. No Atlas files were changed.

## 1. A census of 81 numbers at two places

Digits run low first. Use four slots for 0 through 80 and five for 89. Write r for the residual y−Vy of the zero-padded suffix. At each place separately, take unnormalized orders R_j of r_j and D_j of Δ_j=r_j−r_(j−2)³. Divide the conserved quantities below by d=R₀ for the table. At one, stored orders use an even variable, so double them for raw orders. This factor cancels on normalization. In all nonunit entries the far tail satisfies R_(j+2)=3R_j. Three cases occur.

|Case|At zero|At one|Conserved quantity before dividing by d|
|---|---:|---:|---|
|Ordinary|77|61|R_j+R_(j+1)−D_j|
|Skip|2|14|4R_j−D_j on the low parity|
|Tie|2|5|4R_j−D_j+e_j/2 on the low parity|
|Unit|0|1|d=0 so normalization is undefined|

Use k in deficits.csv as the starting index. The ordinary formula holds at every j≥k. For the others take j=k,k+2,…, x=R_j and y=R_(j+1). In the skip case 3x<y<6x. In the tie case y=3x. Choose the sign σ that cancels the leading term in r_(j+1)−σr_j³, and let e_j be the excess above 3x of the order of that difference. For skip set e_j=0. In both cases

    D_(j+1) = D_j + 2x
    D_(j+2) = D_j + 8x + e_j
    e_(j+2) = 3e_j.

This is why a correction of e_j/2 restores a constant. The seven ties are 38,73 at zero and 13,26,53,67,80 at one. The sole unit is 40 at one, the word 1111. Across the 81 seeds, the two case labels and two normalized constants give 40 profiles. These are local data for a specified width. For instance 11 and 35 padded by one zero (22010) both have ordinary constants 12,12. Before that zero 35 has 117/10,9. There is no unique constant identifying the integer.

### Proof and checks for the three cases

Use w=(1−3V)r, the scalar costs L_j and the normalized ghost argument of Eleven-35 §I. Compute lower bounds W_j on ord w_j by the update in that proof. At zero initialize with L, replacing indices 0,2 by 1,3 and closing under carries. At one start in the centered coordinates y=[1]+Y with Y=−S([1]+[s])−S([1]+[−s]). Its residual is −D₁(s)−D₁(−s) so the terms 3[s] and 3[−s] cancel in w. Use L with first cost 2. While centered, a digit c acts on Y by the digit c+1 modulo 3, retaining the center only for c=1. This follows from [1]+[1]=[−1]+V[1]. Use the propagated lower bound on the first coordinate until the center disappears. Thereafter insert the measured first order. The code in testall.py implements this rule. The exceptional seed with the center still present has no normalized entry at one.

The files s0 and s1 contain the first eleven orders and nine discrepancy orders from integral ghost inversion. classify.py checks no entry used in the census reaches its precision ceiling. For the ties the extra contacts are measured separately in tie0 and tie1. The independent h0,h1 controls continue seven cases through indices 11 and 12. For example, for 73 at zero the low slot j=9 has x=972, D_j=3645 and e_j=243. This predicts 11664 and 17496 at indices 11,12, as found.

For output slot n, an earlier ordinary difference at u≥2 costs at least

    D_u + (3^(n−u)−1) min(R_u,3R_(u−2)).

This is the first binomial term in the normalized ghost. Denominators are constants for series order and are combined before reduction. The Witt term at u costs at least 3^(n−u)W_u. Indices zero and one cancel identically. The program checks all competitors to n=40. When a higher-order cancellation will be needed it checks the preceding expansion through that extra precision too.

For the ordinary case the immediate predecessor wins. The leading difference is −r_(n−1)² Δ_(n−1), since the earlier inherited cube can be replaced by the current term at that precision. Adding 2R_(n−1) to the old order proves conservation. In the other two cases a low slot j gives Δ_(j+1) beginning with −r_j² Δ_j. Two steps later the competing terms through relative e_j give

    Δ_(j+2) = (r_j² r_(j+1)² − r_j⁸) Δ_j + higher terms.

The two-step direct coefficient comes from the linear term of the ninth power divided by nine. For skip, the eighth power wins. For tie the difference of squares has excess exactly e_j since the opposite factor has nonzero leading coefficient. Cubing the old contact gives the next one. Errors from Δ_(j+3) and Δ_(j+2)³ cost strictly more than 9x+3e_j, since e_j≤x/2 and 3x<D_j≤(17/4)x in the tested tie families. The identity for e follows. The leading orders on the two parities therefore continue to triple.

To check the finite cutoff, the W bounds grow by at least nine every three slots from slot 32 onward by the closure argument in Eleven-35. The strict targets without subtracting the positive constant grow by less than nine over three slots and by less than three per slot. The program checks W above these stronger targets from 32 through 40. For every fixed u<32 both the old Witt cost and even the pure binomial increment exceed the stronger target at 40 and then outrun it. For u≥32 the Witt costs stay above target. For ordinary differences at fixed lag the comparison of the first binomial term against the target cancels the same constant on both sides and scales by three every two slots. Lags at least three are automatically too expensive. In the ordinary case lag three alone contributes at least 26R_(n+1)/9, above R_n+R_(n+1). For skip and tie, lag three into a high slot costs at least 26x/3 against at most 6x+3e_j/2 with x the preceding low order. Into a low slot of order x it costs at least 26x/3 against at most 4x+e_j/2. Larger lags only increase these lower bounds by the two-parity scaling. The margins on neglected higher binomial terms are at least D_u−R_u in the leading comparisons, exceeding the required extra contact when present. This closes the induction.

### A decisive limit on prediction

At both places 28 (1001) and 30 (0101) have identical R and D tables through coordinate ten. The ordinary rule therefore makes the entire infinite order sequences identical. The initial raw orders are (4,12) for both. Appending 1 gives (10,38) for 28 and (12,36) for 30. The first has unequal scale factors, the second equal factors. Thus even the infinite list of these orders and discrepancy orders does not determine strict survival. Coefficients can matter immediately.

## 2. Entering eleven from other seeds

All 80 positive four-slot seeds and 89 at five slots were checked at both places. After padding, the new first order is the reference unit at each place. No assertion is made that the preliminary padding itself is strict relative to the unpadded seed. In particular 40 needs to leave its unit case. Zero was excluded from this transport test.

|Zeros before the length-12 stem|Stems certified simultaneously for all these inputs|
|---:|---:|
|4|116|
|8|124|
|16|188|
|30|228|

These are sufficient counts, with no minimality claim. One common stem after four zeros is 111112021110. The resulting deficit is 11 at both places. Here is why the finite counts imply an infinite result.

common.py propagates the elementary scalar order bounds 2q,4q for even and odd slots, q=3^floor(k/2), using the centered convention above. For the exceptional starts 37,38,40,73,74 first append a zero and use the separately measured first six orders. For the others use the starting six orders. Every positive slot now costs more than the first d. To pad once more, lower bounds p_k on raw orders at positive slots advance to at least the minimum of

    p_(k+1), 3^k d + p₁−d,
    3^(k−j) p_(j+1), (3^k−3^j)d+p_(j+1) for 1≤j<k.

The scalar is [X]. A pure slot-zero carry must use the shifted slot zero. If a positive input is cheaper per weight than d, charge the cheapest rate. Otherwise charge d per weight plus the excess of one positive input. This proves the alternatives. The elementary parity bounds continue for the omitted tail by weighted homogeneity. The finite calculations retain more slots than needed for the subsequent transfer.

Compare the padded residual with the formal residual [X] having exactly the same first series. jets88.py runs the sensitivity bounds backwards to require the order d' at the penultimate stem position and its next slot through 5d'/3. Here d' is the formal endpoint order multiplied by the new starting order. The earlier proof for the formal stems gives those two exact orders, and all earlier first readings are included in the test. atlas11.py compares these needs to the minimum available bounds across starts. Independently propagate W bounds through padding and the stem. The guards before the last zero, in units d', are at least (1,3/2,4,31/6,79/6,190/6). In Eleven-35 §I notation, x has order 1 and b has order 5/3. Thus J−X³ has order 11/3. At slot two the normalized ghost identity gives K=X³−x³ through order five, since U₂ costs at least 31/6 and the other omitted powers cost more than five. So K begins with b³ at order five. The Δ₃ and Δ₄ calculations and all subsequent height checks of that proof apply. The longer propagation here keeps the tail checks beyond the threshold 19 plus the number of processed digits, including a full period of three. For an arbitrary tall start, every11.py instead uses W_j bounded below by min(R_j,3R_(j−2)) closed under carries. This bound grows at least threefold every two slots in its tail, which suffices by comparison with the targets before the constant is subtracted. A shift and closure preserve this two-step growth past at most one further index per digit. The code checks beyond that threshold. From a tall start, 26 zeros suffice for all 228 stems.

## 3. All 88 at both places

The full seed is 2201000, encoding 35 and three zeros. The 88 omitted words start with six ones and have fifteen further digits. All 691 distinct stops now satisfy raw orders (10f,8f), where f is the formal table f88. The maximum raw orders were 1,117,620 and 894,096. The second stored variable has half the physical order. The new replay computes the integral ghost residual through nine appended digits then uses exact truncated local operations in the field. It is independent of the formal terminal readings as coefficients. Those readings set the expected precision and are tested at every step.

For reproducibility, if the input first order is d and its possible perturbation starts above b≥d, the scalar at slot k has order at least v=2qd or 4qd. Its perturbation costs strictly above min(v+q(b−d),cq d+b−d), using c=10/3 or 6 by parity, omitting the second bound at k=0. These cutoffs use the inherited [local expansions](https://github.com/berXpert/witt-carry-atlas/blob/e11205190e3b1454f0d5f5bb19f906445ddb5986/research/chapter20/tree/astra-zero-memory/arithmetic.md). The low terms are q-th powers. A zero uses the exact [X]. For a carry into k, changing a variable at j<k leaves weight 3^k−3^j charged at the least cost per weight among lower slots. Invert these inequalities, rounding required precision upward, taking maxima across descendants. prep88.py includes the demands of lower powered slots in ghost inversion. At each step calc88.cpp evaluates the scalar polynomials computed in scalar88.cpp and adds the shifted coordinates using integral powers before reduction. All terminal orders are also compared to f88. check88.py verifies the earlier two-bit rule, including conditional entropy 7/11 bits for this finite distribution. No digit edits were needed.

The 88 endpoints have lower tail bounds u>d and v≥2d in the parity notation of the prior work. Consequently four further zeros are strict and restore the tall guard. The unchanged sufficient graph covers the other 14,348,819 continuations and permits five more zeros after them. Thus all 14,348,907 length-15 continuations under 000111111 pass and can take five further zeros, conditional on the inherited graph proof. This is a finite region. In particular, no single arbitrary tall state was assumed to have the specific coefficients of 35.

## 4. Why the third 72 appears

Take the eight four-reading cases at the common prefix 111111200. Use formal units and let X,J be its first two residual series. Put Z=J+X⁵+X⁶. In the formal and both actual tables,

    ord X=54,  ord Z=342,  ord(Z³+X¹⁹)=1044.

Let B be 1224 if positions 12 and 18 agree, 1296 otherwise. The delayed cases have position 10 equal to 1 in the first group or 2 in the second. The reduced two-coordinate model sets all slots beyond J to zero. Its terminal polynomial through excess 72 is

    X^B + X^(B−18) (Z³+X¹⁹)                 in the immediate cases
    X^(B−18) (Z³+X¹⁹)                       in the delayed cases

where terms of greater order are suppressed. In the delayed cases both candidate monomials have order 54B+54. Their cancellation delays them to 54B+72, since 1044−18·54=72. This is a direct local explanation of the split.

symbol72.cpp substitutes X=t^210, Z=t^1331 into the reduced model and decodes the monomials in symbol.log. The weights are coprime and the largest cutoff is 273412, below 210·1331. Nonnegative exponent pairs cannot collide in the retained range. The weight of Z exceeds its nominal 210·19/3 by one. A term of true excess ≤162 has encoded weight ≤210B+630+205, inside each cutoff. verify72.py evaluates the decoded series with the actual X and Z. The full and reduced readings as series first differ at excess 162 for each of the 24 comparisons. The agreement to excess 72 is therefore checked for these inputs. This does not identify the contact identity here with the earlier invariant 3B−A=72.

## 5. What eleven contributes to dimension

The 9,718-state minimized language comes from 617,391 reachable subsets of a digit trie. Keep those subsets so we can distinguish the presence of the actual tall starting condition, state 0, from mere containment of a future language. Of them 54 already contain state 0. Cumulative counts within one, two, three and four more digits are 42,048, 88,451, 417,515 and 617,391. back.py reconstructs the subsets from the prior transition table and checks that minimizing gives m4.npy exactly.

Thus any word accepted from tall admits a repair of at most four digits to tall. Pad any short repair with zeros. Append 26 zeros and any selected stem of length 12 from §2. It visits deficit 11. The resulting coordinate orders start 1,3,5,9,15,… and the tail triples every two indices. Four zeros restore tall by the same zero estimates. This construction has 46 extra digits per free word including the repair. The repair can be chosen deterministically for each word.

Take the certified length-n words, whose number is at least c λ^n by the positive integer flow of Eight-35, λ=2.99990774456618. Concatenate independently chosen words with the stated insertions and cycle through all 228 stems. Fixed lengths give distinct cylinders and the uniform product measure has dimension at least log₃(c λ^n)/(n+46). Taking a supremum over n shows that the subset visiting **every one** of the 228 eleven families infinitely often has Hausdorff dimension >0.99997200806 under the same local arithmetic assumptions. One can use constant n for each approximating construction. There is no cost in the limiting lower bound. This does not increase λ.

If one could exhibit 3^(n−o(n)) strict continuations from tall with a uniform o(n) return cost at unbounded lengths, the same argument would prove dimension one with all these visits. The 28/30 comparison explains why a proof relying on conserved orders alone cannot generally certify such words. A targeted next step is a coefficient test that detects whether a cancellation changes the ratio between places before excluding a branch.

## Replay

Run bash check-all.sh in a scratch folder with Python 3 and NumPy. GRAPH=1 adds the full pre-minimization check and uses more memory. GHOST=1 recompiles the selective series runs with g++ and GMP/GMPXX. The graph transitions and prior formal and arithmetic tables are inherited inputs. The new series calculations were run individually during this round. The combined optional GHOST script has not been run end to end. No external library access or repository changes are needed to use the archive.
