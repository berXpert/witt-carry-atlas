# A fifth trit and an expanding difference inside 35

Chapter 20 exploratory research. The graph and finite tables are computer-assisted. The zero-ray argument is a proposed proof conditional on the earlier entrance and ordinary-tail lemmas. No Lean verification. No proof of dimension one.

## 1. Witnesses at two widths

Use the baseline and normalized prediction of Interruptions-35 §2. In each of two classes divide the orders by the first order at that place. Both places and both widths give exactly the same measured profile through slot seven.

    R = 1, 2, 3, 6, 9, 18, 27, 54
    D = 5, 21/2, 27/2, 63/2, 135/2, 126

The first-order pairs in stored variables are (216,324) at width 12 and (432,216) at width 13. The high precision calculations retain 93 out of 114 selected words and 99 out of 120 respectively. All retained targets differ within their class. Direct local tables supply the first eight R and six D readings. The ordinary ghost comparisons in testall.py from slot seven give the remaining baseline through slot ten. In particular D₇ is 126 in first-order units. Extrapolation from six would give 121.5 and is invalid. The resulting ordinary deficit is 54+81−126=9.

Consequently each width needs at least five supplementary trits because 3⁴=81. The archive supplies the witnesses, not a global decoder or an upper bound. The observed identical normalized profile does not imply a bijection of the sets of predicted targets.

## 2. One coefficient for 176 omissions

In the notation of Interruptions-35 §5 the remaining R words, oriented with sign 1 at position five, pass through 1020111, 1020112, 2020111 or 2020112. The first pair previously discarded its second output starting at weight 60. In all four cases the actual leading term there is +1 times the tenth power of the first series at stop five.

For the symbolic check start with independent slots of weights 6,36,54,81,162,243,486,729,1458. Compute the seven digit changes directly by integral Witt addition in local.py. In working backwards from a required output cutoff h at slot j include earlier slots i at least through floor(h/3^(j−i)). The input shifted slot j+1 is needed through the resulting cutoff. A scalar starting in degree k of a variable of weight d needs that variable only through h−(k−1)d. The last step uses d≥168, checked in the forward pass. The first slot at stop five has weight 48 and leading monomial −t⁸ in the original variable t of weight six. The second at stop seven has the unique term t⁸⁰ through weight 488. Repeating at a higher cutoff gives the same result. Since the first slot at stop five has no further terms through weight 58 as checked by audit7.py, the replacement z⁶⁰ + O(weight 61) is valid in the pair coordinates. Here z has weight one in the pair convention. The sign of the tenth power is positive.

With that replacement, better.py applies the earlier rooted expansions and tests. Among 88 representatives, 16 give excess 45, 56 give 135 and 16 give 405, all below 4374/5. Reversal doubles these counts. As before, the prepared input and early return lemmas, including sign symmetry, are hypotheses of the arithmetic interpretation. This is a symbolic guard check, not a full direct two-place replay of all words.

## 3. The zero ray

Use first-order units separately at both places. After 2201000 and m further zeros set

    h=m+5, q=3^(h−1), b=6+2m, a=9/5 or 2 respectively.

Write X=r₀, J=r₁, R_i=ord r_i, D_i=ord(r_i−r_(i−2)³). The claim is that the ordinary tail starts by h+1 and has constant

    C_m = a q − 12m − 24.

Hence C_m=3^m(C₀+24)−12m−24 and the second constant minus the first is (81/5)3^m. The claim concerns conserved tail readings at each finite stop. It does not identify the limit of the underlying series with the limit of the deficits.

### Induction data

Assume R₀=1, R₁=1+b, R_(i+1)≥3^i+b for 1≤i≤h−2, and

    R_(h−1)=a q/3, R_h=q, R_(h+1)=a q, R_(h+2)=3q.

From h−1 onward orders triple every two slots. From h+1 onward D_j=R_j+R_(j+1)−C_m. Also r_h agrees with σ X^q beyond order q+b for some sign σ. The entrance data in root0 and root1, together with the ordinary-tail argument of One-path-35 and seedtest.py, give the base. base.cpp checks the last congruence through order 121.5 exclusive in both normalizations, well beyond 87.

### The carry at the critical slot

A zero sends r to r'=Sr+[X] in Witt addition. Write E_i=r'_i−r_(i+1) as an ordinary coordinate difference, e_i its order. Thus X'=X+J. For j≥1 write the ghost equation over integral lifts, dividing by 3^j. With Y_i=r_(i+1), it gives

    E_j = −A_j − Σ_(1≤i<j) ((Y_i+E_i)^(3^(j−i))−Y_i^(3^(j−i)))/3^(j−i)
    A_j = ((X+J)^(3^j)−X^(3^j)−J^(3^j))/3^j.

Perform the order comparisons in characteristic zero before reduction. Each left side is integral by the Witt polynomials. Use coefficientwise lifts respecting the lower orders. A summand containing a rational denominator cannot be reduced in isolation unless integral at the orders used. Below we discard the entire high-order part before reduction. For t=J/X, A_j equals X^(3^j)(t+(3^j−1)t²/2) modulo terms of order at least 3^j+3b. This gives e_j=3^j+b for j≤h−1. Indeed each earlier i contributes at order at least 3^(j−i)(3^i+b)≥3^j+3b, by the induction data. The comparison also holds for the lifts.

At j=h only i=h−1 can enter through order 3q+2b. The summand is Y²E+YE²+E³/3 with Y=r_h and E=E_(h−1). Use Y=σX^q up to errors strictly above q+b, choosing lifts of the leading series accordingly (or reducing the integral low terms first). The t and t² terms in −A_h−Y²E cancel modulo three, since the two quadratic coefficients are congruent. The term −YE² survives alone with leading part −σX^(3q)t². Therefore

    e_h=3q+2b.

For subsequent order comparisons choose lifts of the output difference at this critical index with that order. Equivalently take Y=σX^q plus a lift of the higher remainder. A subtlety is that an unreduced ghost lift of E_h might still contain multiples of three starting at 3q+b. For this reason the following tail step tracks unreduced orders separately.

### Tail comparison

Set K=a q−2b. The proposed reduced orders for j≥h are

    e_j=R_(j+1)+R_(j+2)−K.

For the lifts use the weaker lower bound e_j−b. In the next equation the adjacent linear term has unit multiplier Y_(j−1)² and gives the desired reduced order by induction. The adjacent quadratic and cubic terms lie strictly above e_j even with the weakened bound, because e_(j−1)−R_j>3b. For i≥h at lag l≥2 the lower bound is

    e_i−b+(3^l−1)R_(i+1).

It exceeds e_j. At lag two the margin is 6R_(i+1)−2R_(i+2)−b>0. At lag three the margin is 18R_(i+1)−2R_(i+2)−b>0. For either parity the target sum triples every two lags while the power of three in the competitor grows ninefold. Terms from i<h and A_j cost at least 3^j, already greater than e_(h+1)=(3+2a)q+2b at h+1 and growing faster thereafter. This proves both the lift bound and the reduced equality.

Since e_j>R_(j+1) for j≥h, the tail orders shift one slot left. At h−1 the same follows from e_(h−1)=q+b. The earlier bounds for the next step follow from the minimum of R_(i+2) and e_(i+1), with b increasing by two. In particular R'₁=3+b because R₂≥3+b and in fact R₂>3+b. For this strict inequality retain R₂>3+b as an additional induction condition, immediate at entry and preserved since R₃≥9+b and e₂=9+b. The congruence at the next h follows from r_(h+2)=r_h³ plus a discrepancy of order D_(h+2)>3q+b+2, the bound on e_(h+1), and X'=X+J.

For j≥h+2 the new ordinary difference is the old difference at j+1 plus E_j−E_(j−2)³. The three orders have common reference R_(j+1)+R_(j+2) with subtracted constants C_m, K, 3K respectively. The cubed term wins strictly. Thus C_(m+1)=3K=3a q−6b as claimed. This also verifies the new tail law at its first required index. The calculation gives a proposed all-depth argument, not a formalization.

Direct independent stops m=0 through 4 give the pairs

    (609/5,138), (2007/5,450), (6321/5,1410),
    (19383/5,4314), (58689/5,13050).

The zero ray is strict by the inherited tall zero bounds. It cannot revisit its own earlier pair while it continues taking zeros. Whether a path with intervening signs can visit every actual pair is open.

## 4. Coefficient response

Use the two representative suffixes and excess normalization of Interruptions-35 §4. Change J by t^342 H with H=u+vt+wt². For all 27 choices over F₃ the change of F₇−F₅, in excess units through 2150 inclusive, is

    delayed      t^1998 H³ + t^2124 H
    immediate    0.

The archive checks every coefficient on the 27 inputs per branch. This proves the finite function identity on the specified three-dimensional input space. It has rank three on the delayed side by the disjoint first three Frobenius positions, and rank zero on the immediate side. Arbitrary long perturbations remain unproved.

## 5. Shared corrections and entropy

up.py builds 629106 reachable subsets, all with a return to a subset containing the start within four digits, and minimizes to 11276 states. Integer bounds place growth in [2.99991135476346,2.99991135476347), giving conditional dimension above 0.99997310347. Exactly 736 histories are missed at length 18, down from 912. Peak rational rank of their prefix-suffix matrices drops from 26 to 22. The peak persists at cuts nine through eleven. These are ranks of unresolved indicators only.

A useful sufficient criterion is a repair map on all 3^n blocks into certified blocks of length n with at most L_n preimages per output and return length at most r_n. Group by return length and concatenate equal-length repaired blocks. This yields dimension at least

    (n−log₃ L_n−log₃(r_n+1))/(n+r_n).

In particular a correction changing at most k digits has L_n≤Σ_(j≤k) binomial(n,j)2^j by counting the Hamming ball. Thus k=o(n) and r_n=o(n) would suffice without any bound on how many coefficients the algorithm reads. Low matrix rank alone does not imply sparse changes. An inexpensive shared coefficient can eliminate an entire family at zero digit cost, as in §2, but no uniform estimate is known.

## Replay

Run bash replay-five.sh with Python and NumPy from this extracted archive. DEEP=1 regenerates the sign calculation and graph. LOCAL=1 rebuilds the main witness and intervention tables using C++17 and GMP. Earlier notes and graph data are inputs. The selected witness tables suffice to verify the lower bounds without the exploratory width scans.

### Two single-digit repairs

At length 18, positions 5 and 14 (one-based) are the only positions where both alternative digits repair every one of the 736 omitted histories. They are reflections around the central cut. Thus adding one modulo three at either fixed position on rejected words and leaving accepted words unchanged gives a map with at most two preimages. It loses at most one bit per block before return costs. This symmetry by itself cannot persist at a fixed position without change. Once a prefix is rejected, all three possibilities at a later position are rejected too.

At length 19 both guaranteed repairs already break. Counting unordered pairs of omitted histories differing only at position 5 gives 864 pairs. Position 14 gives 544. The replay counts pairs by following both graph states with identical digits everywhere except the specified cut.
