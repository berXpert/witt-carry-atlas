# 35, 89 and the masks of genuine failure

Chapter 20 research, reading ternary addresses low digit first. The tree starts after 2201000 and requires the strict comparison 4D=5E_raw>0 at every stop. The arithmetic interpretation assumes the [Atlas local lemmas](https://github.com/berXpert/witt-carry-atlas/blob/main/research/chapter20/tree/astra-zero-memory/arithmetic.md), the earlier bundled arguments and the additional estimates below. No full two-place depth-20 replay or Lean verification is claimed. The graph, polynomial recursion and finite decoder tests have separate scopes.

## 1. A necessary recurrence theorem for actual failures

Draw a mask by choosing zero with probability 1/3 independently at every position. Fill the other positions with independent fair signs. This is uniform ternary measure. Let F_n be the set of length-n masks admitting at least one assignment whose **first arithmetic failure** occurs at n. A failed certificate test does not define membership.

**Theorem.** Assume every finite mask has a surviving filling, as supplied by the [prescribed-mask theorem](https://github.com/berXpert/witt-carry-atlas/blob/main/research/chapter20/tree/astra-zero-memory/README.md). If infinite survivors have zero uniform measure then almost every mask has prefixes in F_n infinitely often.

Indeed, on a mask with a last such encounter, take a surviving filling up to that encounter. Every continuation along the mask survives, because otherwise there is a later first failure. This gives positive conditional probability, at least 2 to the negative number of signs so far. If there is no encounter the conditional probability is one. Integrate over masks. This argument needs no independence between failure events.

Consequences for proving dimension one:

* Any positive mask measure of finite recurrence suffices. In particular Σ Pr(F_n)<∞ suffices. Here Pr(F_n) is the sum of 2^s / 3^n over its masks with s signs.
* Under zero survivor mass, even restricting F_n to zero frequency within any fixed positive tolerance of 1/3, the limsup of log₂ |F_n| divided by n is at least H₂(1/3)=log₂3−2/3=0.918295834… . Indeed for any small ε take a narrower typical band where each mask has mass ≤2^(−n(H₂−ε)). Exponential growth below H₂−ε makes the sum finite there. The strong law puts almost every path eventually in the narrower band. This improves the earlier 0.9146 threshold. The exponent is sharp for this projection argument since all typical masks together have this rate as the band shrinks.
* A finite automaton containing all genuine failure masks would have to allow a continuation to acceptance from every reachable state. Otherwise the cylinder reaching a dead state gives finite recurrence. A regular cover with growth below 2 therefore suffices, since reaching acceptance in bounded additional length from every prefix forces growth 2. The same criterion holds for any cover with uniformly bounded completion delay.
* The theorem gives infinitely many encounters, with no claim of positive density. In particular, a proof of zero density alone would leave open sparse infinite recurrence.

There is an additional test within each mask. For a fixed mask write s_n for the sign count, b_n for its number of first-failing assignments and L_n for surviving assignments through n. If conditional survival probability is zero, L_n/2^s_n=Σ_{j>n} b_j/2^s_j. By the Atlas almost-every-mask estimate, eventually L_n≥2^(α s_n) for α=0.99990874. Thus Σ b_j 2^(−α s_j) must diverge almost surely if total survivor measure is zero. Otherwise the tail above is o(2^((α−1)s_n)). So even infinitely many encounters can be harmless if the failing assignments are sufficiently sparse. Neither summability condition has been established for actual failures.

## 2. The four-sign cases

All 88 universal omissions in this group can be routed by retaining the next coefficient. Use the notation of First-failures.md, in the orientation with final run 1212 or 1222. State 926 has first coordinate A, discrepancy E and label 1. The pair 2c has b=−1. By equation (3) the tested discrepancy is

    E³ − (2−c)A⁷ + c A⁵E + A³ c E² + O(15/2)

in A units. The last sign 2 is a tie. It suffices to show a common order at both places. Then either following sign and 00 lead to contact. State numbers use the original unminimized rows.

### 32 from G697

In pre-G units put ord X=1, ord H=e=15/4. On the path G, sign, zero, s, d, zero, 1 the successive leading pairs after s and d are (−sH⁴,X²⁷) and (X²⁷,−sH¹²) by §4. Thus A∼−X⁵⁴ and E∼−sH³⁶. The leading ratio E²/A⁵ is −1 since all nonzero leading units are in F₃. For 22 the tied contributions are E(E²−A⁵), nonzero at order 15/2. Here (3) alone is insufficient at its error endpoint. Use (2) with k>2+t and the odd spread ≥3 at 926 as in First-failures §F12. The omitted terms are then strictly later than 15/2.

### 40 from G303 and G352

Here e=7/2, s=1, d=2. The old return has κ≥25/8 from L or the complete zero lower column with β=0 (the endpoint test at 13/2 gives a lower bound even if it cancels). Write Z for that old first coordinate. Equation (6) and the tied zero give X=±Z²+O_Z(3), H=±Z⁷+O_Z(7+1/8). Hence H¹⁰⁸−X³⁷⁸ has order at least 378+27/16 in X units by Frobenius.

After the first sign from G the pair is −c₀H²+O(9), X⁹+O(12). After zero and 1 the pair is −H⁴+O(16), X²⁷+H⁸+O(29). Indeed the shifted odd roots before the zero are X⁹+O(12), the intervening zero has first series −c₀H²+O(9) and second of order at least 21, and the next scalar contributes H⁸. The same even approximation holds at positive rooted indices. After 2 this gives R=X²⁷−H⁸+O(29), J=−H¹²+O(48), also at the required shifted odd index. The final 01 gives A=−R²+O(69), E=−H³⁶+O(114) by the zero exit (the term from J³ dominates, and the first zero carry in slot two costs at least 3·81 here). Thus in E³−A⁷ the leading terms cancel but the relative order-one correction in R¹⁴ has nonzero multiplier 14. The discrepancy has order 379 in X units. The subsequent terms in the pair formula cost at least 396.

### 16 from G254 through G1968

Let Z be the first coordinate at 17 or 41, with old return κ=3+δ, 1/5<δ<1/3. In Z units the T before G254 has X₀=±Z²+O(3). By (6) its discrepancy E₀ has a nonzero term at 7 followed by one at 7+δ, from Z⁴ times the old remainder, with all other displayed errors ≥8. At G254, H₀=X₀³+E₀+O_X₀(4). In X₀ units the next zero has first Y=H₀+O(9) and I−Y³=−E₀³+O(12) by cubing the positive even root X₀³+O(4). The subsequent sign a therefore gives U=−aX₀⁶+O(13/2), discrepancy F=X₀⁶E₀³+O(17) by §4.

Repeat 0a, tie, zero. In U units equation (4) gives X=−aU²+O(3), H=U⁴F+O(7) since k≥5. Now ord_Z X=24 and ord_Z H=81. In Z units H has a nonzero first relative correction at 3δ<1, inherited from E₀³. All other errors cost at least one relative Z unit. X has no correction below one. At G1968, e=27/8, so the 01 exit has A∼−H² and E∼−H²X⁹. For 22, E³ wins directly. For 21 the initial comparison is H⁶(H⁸−X²⁷). Since X leads with −a, this survives for a=1. For a=2 the next term of H⁸ wins at relative 3δ, with multiplier 8. Indeed the exit errors are later: in X units the intervening zero gives Y=H+O(9), I=X⁹+O(12), K≥27, so A+H² costs ≥9 and E+H²X⁹ costs ≥min(5e,18). The relative corrections exceed 3δ/24. This gives common orders even in the last four cases.

### Counting

The new graph has 644,512 reachable subsets, return distance ≤5 and 11,948 minimized states. Integer ratios give [2.99991141651052,2.99991141651053) and the conditional strict dimension **>0.99997312221**. The depth-20 universal omission set is exactly the old one minus these 88. Its 184 words occupy eight masks. There are 69,892 entrance omissions at depth 20, of which 46,996 are first graph rejections across 230 masks. At depths 18 and 19 first graph rejections number 736 and 5,424 across 15 and 57 masks. The 230 give a finite upper cover for genuine first failures only if earlier certificate omissions that survive arithmetically are handled too. The eight universal masks alone are not such a cover.

### Why this still leaves a gap

A toy tree keeps all zeros free and forces positive signs only at sign numbers 100²,101²,… . It has zero uniform mass by independence, yet dimension one. Giving each forced sign the full nonzero probability and otherwise using the ordinary digit law bounds every length-n cylinder by 2^√n 3^(−n). This proves full dimension by the mass distribution principle, and every mask admits a filling. Almost every mask encounters genuine restrictions infinitely often. The example shows exactly why recurrence is an obstruction to proving positive mass, while dimension one might still be obtainable by controlling the cost of repairs.

## 3. Signed coefficients and a height bound

In the notation of First-failures §F10 the new offsets are 324 and 162 at generations 10 and 11. Both are read from 360 normalized coefficients by the tied-coordinate reduction in that note. They are formal computations, without an independent full-residual replay at these sizes. Changing the initial 11222 to 11122 and 122111222 to 122111122 preserves the uniform endpoint states. The offsets at n=5,6,7,8 change from (6,36,18,108) to (6,54,18,162). Thus the endpoint alone does not determine the offsets. The two-step factor three persists where compared in this second sample. Freeze 972 and 486 next for the original itinerary.

For the signed return recursion in Entropy-729 §2 take the coprime pair p=(P,Q), degree d=max(deg P,deg Q), and M=I+z v f with v=(1,h)ᵀ, f=(a−ch²,ch), h=b−a. Since f v=a, det M=1+az. Any common factor introduced by M divides this determinant by the adjugate identity and coprimality. Its degree is exactly one if p(−a) lies on line v, zero otherwise. Call this decrement j. The raw degree increment i is one if f does not kill the leading vector. If f kills it, the vector at degree d after updating is the old leading vector plus a multiple of v. They cannot cancel, and the new line is different from v. Thus d′=d+i−j exactly.

Track b and four projective lines over F₃: the independent endpoint, leading vector, p(−1) and p(1). The endpoint moves by M(−1), dropping paths that kill it. Allow every new evaluation line where division removed a zero, and every leading line different from v when i=0. Otherwise the moves are determined. This relaxation has 768 reachable states. For each sign pair charge (3/4)^(i−j) and use the largest successor potential among the allowed choices. height.py verifies in every row with integers that summing these terms times successor potentials costs less than 3.252 times the current positive potential. The weight telescopes to one for returns to Q=0, since a reduced pair there has d=0. Hence the return count grows at most as O(3.252^n) per n pairs. Together with the cap-six lower calculation this gives

    0.37298 < signed exponent < 0.53671

in base three per digit, improving the previous 0.56000 ceiling. The endpoint is updated independently of the polynomial divisions. This model does not yet cover all arithmetic failures.

## 4. Is 89 necessary?

The decoder supplies each factor's known class (p,q) from the guarded zero-ray measurement C(m)=p·3^m−q−12m, and a supplementary label. Deletion of j removes all rows containing j as a factor or as the product. At place one in the 729 sample, deleting 89 leaves the minimum exactly 18. Using the same 17-clique in proof624.py, 5×87 and 8×71 are forced to identical input codes but have distinct outputs. Of the alternative partners for 5 under this particular forced-code test only 87 and 89 work. The same contradiction survives deleting 23 separately. Restricting the old upper assignment suffices. By contrast, deleting any one of 5,7,11,22 gives an explicitly verified assignment with at most 17 labels (deletion.py). This tests dependence on a table, not intrinsic primality. The auxiliary search deleting 35 was interrupted without a conclusion.

At width seven read all 1,458 additional minimal addresses followed by 000, retaining the old samples. I used precision 500 for new prefix readings and 9000 for full readings, with the older guards and cutoffs. 1,182 and 1,106 addresses pass at the two places, supplying 2,277 and 1,277 products. Conflict cliques give at least **17 and 32** labels respectively. These are lower bounds only. At one, 87 and 89 agree on all six available common partners 2,5,7,8,10,17. The new partner 17 separates 8 from 89, which the smaller table could not do. Both 87 and 89 can occupy the same position in an independently checked 22-clique. At zero their common partners are 2,3,6,9,18, with disagreements at 2,6,18. Missing partners are unknown. These separate-place tests do not solve common encoding.

### The three outputs

At zero, 23,87,89 all read (162,24). For each k=0,…,6, the multiplier 2·3^k gives the following classes. The longer focused replay uses precision 1000 for prefixes and 18000 for full reads.

| Factor | Product at k=0 | (p,q) for the seven tests |
|---:|---:|---|
|23|46|(243/2,21)|
|87|174|(729/5,24)|
|89|178|(162,24)|

The identity 174=3·58 links the middle output to 35. In fact every 3^k multiple of 31,35,58,62 tested at k=0,…,6 has (729/5,24). The extra k=7 for 58 comes from the 87 ladder. Also 44=2·22 and 46=2·23 give identical readings after each scaling, while the guard for 22·3^k itself is inconclusive throughout. Do not infer equality of all futures from two parameters. The measured persistence under adding zeros on the low side is a conjecture beyond the sample. The apparent connection of 23=2·11+1 and 89=8·11+1 has not been explained by a general law.

## Replay and next tests

Run bash run272.sh with Python and NumPy in the extracted directory. DEEP=1 regenerates heavy computations with C++17 and GMP. Older scripts and tables are included. The direct checks of substitutions and cliques are independent of the decoder search. Explore next:

1. Prove a low-side zero stability lemma for the three product classes. Test where 87 and 89 separate at one.
2. Construct a finite cover of genuine first failures and search for a reachable state without an accepting continuation. A cover of certificate omissions would be too broad.
3. Test the 184 outstanding words through their eight masks, and replay the 88 new derivations at both arithmetic places.
4. Compare the 972 and 486 predictions with the alternate seeds and derive the coefficient transformation.
5. At the singular projective update keep the first derivative, constraining the line after division.
