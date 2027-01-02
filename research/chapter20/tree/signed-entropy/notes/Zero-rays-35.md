# Zero extensions and unavoidable edits in the certificate for 35

Research note for Chapter 20. The integer graph tests are independent of their arithmetic interpretation. The latter depends on the local lemmas and the earlier conditional constructions. No Lean verification is claimed.

## 1. Widths

extend.py inserts every two-digit block at every cut in the previous selected width-12 and width-13 lists. After deduplication there are 8554 and 10234 words. At precision 2250, sixsearch.py compares only R₀,…,R₃ and D₂,D₃ at each place, capped, and excludes capped targets. The largest observed counts of distinct normalized target sextuples within one such group are 123 and 70. Capping may join full classes, and the sample and exclusion may miss witnesses. Neither number bounds the maximum in the full universe. The sixth trit requires at least 244 distinct predictions in one full class. This remains open, as do global five-trit upper bounds at 12 and 13. The previous 93 and 99 are full-class lower bounds.

## 2. Extending the zero-ray argument to the two factors

Use minimal ordinary ternary addresses read low first, then three zeros. The starts are 21000, 12000 and 2201000. These have different widths. Compare the local ordinary deficit C=(R_j+R_(j+1)−D_j)/R₀ once the tail stabilizes. We normalize R₀ to one in the proof. With m additional zeros define

    A(m) = (243/2) 3^m − 21 − 12m
    B(m) = 162·3^m − 24 − 12m
    G(m) = (729/5) 3^m − 24 − 12m.

The proposed all-depth pairs at zero and one are

    5      (A(m), B(m))
    7      (A(m), A(m+1))
    35     (G(m), B(m)).

The two equalities and the shift compare deficits only. Multiplicative inheritance for arbitrary products does not follow. The normalized gap for 35 is (2−9/5)81·3^m. Its denominator five enters through the first-place ratio 1458/810. Nothing here forces it to be a prime divisor of a general input.

### Audit and extension of Fifth-trit-35 §3

Use its induction with h=h₀+m, q=3^(h−1), b=b₀+2m. The entry parameters (h₀,b₀,a) from pr.cpp are

    5 and 7 at zero       (5,11/2,3/2)
    7 at one              (6,15/2,3/2)
    5 and 35 at one       (5,6,2)
    35 at zero            (5,6,9/5).

The assertion becomes C=a q−6b+12. verifyfamily.py checks all entry inequalities, including the strict R₂ guard, the contact of r_h with a signed X^q, and the tail comparisons starting at h+1. It checks two additional stops for each factor. The preceding archive checks four for 35. These are computer-assisted starting data.

For clarity, the critical step of the proof uses the carry E_i in r'_i=r_(i+1)+E_i for a zero. Up to h−1 the ghost computation gives ord E_i=3^i+b. At h the quadratic part leaves ord E_h=3q+2b. Indeed in the divided ghosts the terms involving t=J/X through degree two in the initial scalar are X^(3^i)(t+(3^i−1)t²/2). The t and t² pieces cancel against r_h²E_(h−1) modulo three. The only remaining term to that precision is −r_h E_(h−1)². The bound ord(r_h−σX^q)>q+b is indispensable here. The cube divided by three is beyond the truncation, so reduction of denominators is unnecessary there.

For the later steps use K=a q−2b and target e_j=R_(j+1)+R_(j+2)−K at j≥h. Keep the unreduced lift bound e_j−b until reduction, as in the preceding proof. The adjacent linear term wins. The higher powers are strictly more expensive since e_i−R_(i+1)>3b. The lag-two margin is 6R_(i+1)−2R_(i+2)−b and the lag-three margin is 18R_(i+1)−2R_(i+2)−b. Both stay positive since the alternating ratios are a and 3/a, in [1.5,2]. Subsequent same-parity competitors grow by at least nine against tripling of the target sum. The early terms cost at least 3^j, and 9q>(3+2a)q+2b throughout. Thus no sign or ratio guard is lost when a=3/2. The new difference compares the three constants C, K and 3K, with 3K strictly largest. Consequently C'=3K=3a q−6(b+2)+12. The remaining order and congruence propagation is unchanged from Fifth-trit-35. This is an audit of that research proof, conditional on the entry and tail lemmas.

## 3. Two readings of 126

For the width witnesses the normalized discrepancy is 54+81−9=126. In the formal response experiment the excess exponents are 1998+3u and 2124+u under a change t^(342+u) in J. Thus the separation is 126−2u. With first order 54 even the unshifted separation is 7/3 first-order units. The comparison of the two 126s therefore depends on units and perturbation. It supplies no invariant identification.

shiftall.cpp and verifyresponse.py check all four cancelling suffixes with u in 0 through 7, 11, 17, 23, 24, 25 and 26. Through excess 2150 inclusive both delayed responses have the stated two terms, and both immediate responses vanish. The previous three-input finite function identity remains a separate test.

## 4. Shortest words omitted everywhere

In up.npy the 736 missing length-18 words all have a path from some live state. At length 19, 192 of the 7824 missing from the start have no path from any state. Every shorter word extends to a length-18 word. Hence 19 is minimal. review19.py computes the missing language and propagates the whole set of live states. The 192 are precisely

    a b c 0 0 followed by one of eight suffixes or its sign reversal,

where a,c are nonzero and b is arbitrary. The eight oriented suffixes are

    11121221211112   11121221212112   11121221222111
    11221221211112   11221221212112   11221221222111
    12221121122121   12222121122121.

This is a Cartesian product, hence rank one at the cut after five digits. All twelve prefixes reach the earlier contact state 15. The inherited contact expansion is applied with four prepared pairs plus the two deeper remainder pairs of the sign calculation. final6.py uses arbitrary remainder at weight 21 and exclusive excess budget 875. The first six tails give unique reference terms at excess 216 four times and 72 twice, with d=4374 and 0<5g<d. The label agrees with the last digit. The last two have an unresolved error contribution. Only the 144 passing full words are promoted at the tall start. The symbolic calculation assumes the contact preparation, deep-slot remainder estimates, early transition and reversal lemmas. There is no direct two-place audit of all these inputs.

raise19.py gives 629830 reachable subsets with repair to the start-containing set within four steps, and 11281 minimized states. The graph growth interval is [2.99991137035957,2.99991137035958). The conditional dimension bound is above 0.99997310821. The extension only adds paths. Of the previous 192 words, 144 now pass from the start and the remaining 48 are still forbidden everywhere. These are certificate gaps, not proven arithmetic failures.

On the earlier graph positions 5 and 14 were the only ones permitting both edits on every length-18 omission. Counting pairs of omitted words differing only in a fixed position, the minimum at lengths 19, 20 and 21 is respectively 360 at 17 and 18, 3324 at 16, and 23872 at 16. At each of these minima there is no three-word fiber, so at least one alternative works for each rejected word. These positional statements concern up.npy.

## 5. Repair game and dimension

Repeat any of the 48 words k times. Every accepted path must differ in every disjoint block. Therefore even offline worst-case repair distance is at least floor(n/19), adding a partial block as necessary. This disproves sublinear worst-case repairs into this single graph. It does not disprove dimension one.

For fixed input blocks of length s, an adversary picks the block and the decoder sees it before choosing an output block. Future blocks remain unknown. With terminal cost vector v, take the minimum over output paths of Hamming cost plus terminal value for each input, then the maximum over inputs. This operator commutes with adding a constant. Starting from zero, an exact repeat of the entire normalized integer vector proves the asymptotic rate. For the refined graph, s=1 repeats from step 59 to 70 with increment one. Thus the minimax rate is 1/11. The other rates are

    s       2     3     4     5     6     7       8
    rate    1/12  1/12  3/38  3/40  2/27  1/14    3/44.

These are separate fixed-block games. In particular the offline liminf and limsup of worst-case costs per digit lie between 1/19 and 3/44. No equality is claimed. The graph is identical for all these games. No extra decoding time alone removes its forbidden words.

A necessary target for a family of certificates with vanishing repair density is that their shortest globally forbidden lengths tend to infinity. A sufficient target is to certify all blocks of increasing length from the common entrance with uniformly sublinear return costs. The latter follows by concatenation, and is stronger than the necessary target.

## Reproduction

Run bash replay-round.sh in the extracted directory with Python and NumPy. DEEP=1 additionally replays block sizes 7 and 8, the larger gap census and the graph construction. LOCAL=1 reruns the selected width, prime and response calculations with C++17 and GMP. The earlier archives provide source data and context. No repository changes.
