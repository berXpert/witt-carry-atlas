# Inside 35 · What would a genuine failure look like?

Exploratory Chapter 20 notes, F10–F14. Digits are in reading order. The strict tree starts at the tall entrance inside 35. I assume the Atlas [local pair, interruption and rooted carry lemmas](https://github.com/berXpert/witt-carry-atlas/blob/main/research/chapter20/tree/astra-zero-memory/arithmetic.md) and the earlier entrance, reflection and return certificates in the bundle. The finite graph results are exact. Their interpretation as arithmetic lower bounds is conditional on those arguments and the extensions below. I did not run a direct two-place coefficient census at depth 20 or a Lean verification.

## F12 · 352 more safe histories

An omission here means a word unreadable from **any** state of the old minimized graph. Reinstating a word at the entrance removes that universal omission. This does not guarantee safety after every possible prefix.

| Signs after last zero | Prior | Recovered | Open |
|---:|---:|---:|---:|
|1|128|128|0|
|2|200|128|72|
|4|184|96|88|
|5|8|0|8|
|6|64|0|64|
|10|40|0|40|

Use the original paths in edges.txt, in the orientation where the first sign after the last zero is 1. Numbers identifying states below refer to the file states, starting at zero. add624.py extracts the rows and includes reflected words. The arguments use common orders at both places, allowing different local units.

### A safe zero exit even at an undecided comparison

All 128 one-sign paths end in state 1968 followed by c01. At this G, 3 < e < 7/2. After c in current units q=9/(2e) lies between 9/7 and 3/2. Section 4 gives the intervening zero order 1 and the final sign order 2 in those units. There is no need to decide whether 3q is above, equal to or below 4. Normalize again. All even roots now have order at least 1, and all odd roots at least min(2,3q/2)>3/2 by the shift and sign scalar bounds.

Three more zeros preserve first order. After the first, positive even roots have order at least 3/2 and odd roots at least 3. After the second these floors are 3 and 9/2. In each step the input shift gives the previous odd floor and three times the previous positive even floor. A positive even carry costs at least 3, and an odd carry above slot one at least 9/2 here. In slot one use K−XJ(X+J), giving a carry cost at least 2+ord J. Thus the second zero gives Z with j=0 and the third gives strict (77). The uncertainty at 27/8 can be bypassed when the continuation is selectable.

### Two signs, ending 12

All three routes reach L, then a tie and zero (1673), then sign 1 and label 2. Section 5 needs the exact defect η=ord(E⁴−uX⁹)−9 in (0,3/4) at L. This proves a common order 2+2η/9 for the final tie, even where the stored label had lost that proof.

* 64 pass G107 with raised κ in (16/5,10/3), then two signs. The new t=1+κ/3 is between 31/15 and 19/9. At G128 e=t. Its next sign gives t₁=9/(2e) strictly between 2 and 20/9. The nontie, zero and sign give η=9(t₁−2)/4 in (0,1/2). There is no intervening pair at L.
* 32 pass 232 or 235. The first nonzero lower column is at index one, giving t=7/3. The return has κ=(4+t)/2=19/6 and G132 reads e=κ. Its c01 or reflected exit has t₁=27/(4e)=81/38. Apply the same immediate test.
* 32 pass 81 or 115 with t=9/4. The return has κ=25/8 at G135 with e=3. The bridge gives η=3(κ−3)/4=3/32 at 346. The intervening pair 12 has b=1 and nonzero ℓ. Equation (3) gives E′=E³+bℓX⁷+terms of order >7. The new X′ differs from X³ at relative order at least 1. In the fourth power the correction at relative 1/4 precedes the cubed old defect at 9/32. It has nonzero coefficient since 4 is a unit. Dividing orders by three gives η′=1/12 at 791.

### Four signs, ending 1212 or 1222

G578 has 15/4<e<4 and G697 has e=15/4. After c0s the interior ratio is 27/(4e), then one sign changes it to 4e/9. The exit 01 gives state 926 with β=1, t=2e/3 and k>2+t. For pair 21, b=2 and ℓ=1. Equation (3) forces order 7 before rescaling for either G, recovering 64 words. For pair 22 at 578, ℓ=0 and t>5/2. Use (2) before truncation. The odd spread at 926 is at least 3 by the exit formula min(3v,6)/2 with v=min(5/2,2e/3). Thus the cubed odd difference costs at least 9. In subtracting b(X′)² the term from K−X³ costs more than 5+t. The term cb²X⁵E at 5+t precedes E³ and all remaining errors of order at least 8. This gives another 32. At 697 the two terms can meet, so this test stops.

In both tied endings append either sign to complete a pair of label zero and then 00 to contact (15). The generator uses these complete continuations. It finds 643,658 reachable subsets, a return to entrance within five digits and 11,912 minimized states. The integer vector ratios enclose growth in [2.99991141633320,2.99991141633321). The corresponding conditional strict dimension is **> 0.99997312216**. At depth 20 the entrance misses 69,980 words. Exactly 272 are universally omitted. The set difference is checked word for word. No genuine failure is inferred for any of them.

## F14 · Failure needs many different zero patterns

Let Bₙ count first genuine failures, Mₙ the distinct zero masks among them, and Tₙ the distinct strings obtained by deleting zeros, retaining length. If the survivor set has zero uniform mass, then

    limsup log₂(Mₙ)/n ≥ 0.9146,    limsup log₂(Tₙ)/n ≥ 0.6630.

In fact both bounds hold along a common subsequence even restricting failures to zero fraction between 0.3297 and 0.3370. A strict upper rate below either threshold for this restricted collection would prove positive measure, hence dimension one.

Proof. Put r=2.99991141633320. The graph gives ≥ C rⁿ surviving prefixes with C>0 by its positive test vector. If survivor mass vanishes, their mass is bounded by the tail Σ_{j>n} Bⱼ/3ʲ of disjoint first-failure cylinders. Growth strictly below r is impossible by geometric summation. Even Σ Bₙ/rⁿ finite would contradict C>0.

For zero fraction q the full ambient count is at most 2^[n(H₂(q)+1−q)], with H₂ binary entropy. This exponent peaks at 1/3. At both indicated endpoints the base is strictly below r by integer comparison in ver624.py. Summing over at most n+1 types leaves the outside exponentially negligible on a subsequence with Bₙ≥(r−o(1))ⁿ. Each inside mask supports at most 2^(0.6703n) signs. Each inside sign string supports at most 2^[n H₂(0.337)] masks. Division proves both claims. These are counting rates per ternary digit, not Shannon entropies of a chosen law.

A useful refinement is to cover only the failing sign choices per mask. If the total covering cost for inside masks, summed over n with weight r^(−n), is finite, the same proof applies. It allows arbitrarily long interruptions. A sparse list of universal omissions at one depth does not supply this cover. A first failure can occur after an arbitrarily long safe prefix. The signed family studied below constrains special sign strings, with no inclusion proved for genuine failures.

A local necessity follows directly from X′=J+F. If the two J orders agree, failure on zero requires ord J=1, and failure on a sign requires ord J=2. At equality the two cancellations must have unequal depths. If the J orders differ, failure requires the smaller to be at most the scalar order. An interruption analysis must retain the second coordinate or prove a common floor above the scalar. A natural next test is to count masks reaching these necessary comparisons with unequal surviving coefficients, keeping the whole prefix cost.

## F10 · The next two coefficients

Use the formal [x] residual and wₙ of Signed-family.md. For D=(J−X²)²+X⁵ after wₙ001, subtract 53·3ⁿ from the order of Dₙ+Dₙ₋₁³. The offsets at n=1 through 9 are

    2, 2, 2, 12, 6, 36, 18, 108, 54.

Both frozen predictions pass. Replacing the last 11221122 block at n=6 through 9 with 12221222 preserves all four offsets. The changed first pair is a tie, so the uniform endpoint update still works. The two normalized series first differ at relative degree 108 for n=6 and 7 and agree through degree 189 for n=8 and 9. Next predictions are 324 and 162. Neither infinite recurrence follows from these tests.

Precision. At n=8 compare.cpp reads the full residual through degree 347892. For n=9 and the alternative use a shorter computation. Write t=x^(3ⁿ), B₀ for the tied coordinate. The odd-stop even roots are −t²+O(t³) by the uniform state. At the tie slot three thus starts −t¹⁸ with error of order at least 19 from the ninth power, scalar and carries. By Signed-family §1 the two zeros give B=B₀+O(t⁶), Y=−t¹⁸+O(t¹⁹), K=O(t³⁶). After 1, X=Y−B² and J−X²=B⁵+2B²Y+O(t³⁰) by the exact scalar. Squaring and adding X⁵ cancels B¹⁰, leaving B⁷Y+O(t⁵⁵). Hence D/t⁵³ agrees with −(B₀/t⁵)⁷ below relative t¹. leanoffset.cpp uses only min(3ⁿ/3,190) coefficients. It agrees throughout these windows with full replay at n=4,…,8 on the original itinerary. This is formal arithmetic, separate from the arithmetic of both places inside 35.

## F11 · Which part of a signed return can be forgotten?

In the recursion of Entropy-729 §2, let (P,Q) be the polynomial pair and (C,D) the independent endpoint pair. Dividing P,Q by their full common factor normalized to constant one preserves every future tie test. Indeed the uncut pair equals a unit-at-zero polynomial times the reduced pair. Each step is a polynomial matrix, so the same multiplier passes through the step. A new gcd simply multiplies that accumulated factor. As the polynomial ring is a domain, Q vanishes exactly when its reduced version does, and its first nonzero coefficient is unchanged. The independent endpoints follow their original recursion without division. This proves the invariant for exact reduction, including repeated returns. It would be invalid to recover endpoints by evaluating the divided polynomial or infer exact vanishing from a finite jet.

At cap six the return component has 119,434 states. After 120 integer iterations its growth per pair lies in [2.2694169190,2.2697117473), above the cap-five upper bound 2.2620776066. The base-three exponent per digit exceeds 0.37298. Strong connectivity gives paths to prescribed terminal states by bounded extensions, hence the same limsup exponent for the corresponding completions. The arithmetic interpretation still uses the all-index pair lemma.

An upper comparison ignores the polynomial tests but forbids killing the endpoint vector, since zero remains zero forever. The 24 reachable (b,C,D) triples have growth below 3.422753679199 per pair by a positive integer vector. Thus the uncapped return exponent in this model is below 0.56000 per digit. The gap is substantial. This bound does not cover returns obtained outside this recursion.

## F13 · Why an extra label is necessary

Use the width-six guarded samples from Entropy-729 §4 with the two known class parameters supplied. Join factors with equal known class if some common partner gives distinct output classes. A clique exhausts a palette of its own size. Every factor adjacent to all but one member is then forced to share the remaining member's label.

| Place | Clique size | Products forced to have identical unordered input codes | Forced representatives | Distinct output IDs |
|---|---:|---|---|---|
|0|13|6 × 103 and 11 × 55|2 and 11|0 and 1|
|1|17|5 × 89 and 8 × 71|5 and 8|1 and 2|

proof624.py verifies the cliques, unique forced representatives and outputs using only the pair tables. This contradiction replaces exhaustive search for the lower bounds. upper729.py checks matching assignments with 14 and 18 labels. Each table needs the extra label because both factors can change simultaneously. These are separate encoders. The sample excludes saturated required orders and retains earlier cutoffs. Additional valid rows preserving these classes cannot remove the contradictions, but could invalidate the upper assignments. No common-encoder minimum or 2,187 extrapolation is asserted.

## Next tests and replay

1. Test 324 and 162 with at least 325 normalized coefficients and vary the earlier seed.
2. Tighten the endpoint upper graph by retaining polynomial obstructions to returning to Q=0.
3. At the 88 four-sign omissions isolate the equal-weight terms at t=5/2 and 7/3. Replay the three new routes directly at both places.
4. Preserve the forced cliques while raising precision and testing common labels before increasing width.
5. Construct an upper cover of genuine first-failure masks in the narrow frequency band, including every interruption and precursor.

Run bash run624.sh with Python and NumPy. DEEP=1 rebuilds the additional large results using C++17 and GMP. The archive includes prior scripts and tables. Read earlier notes for hypotheses and generation of the starting graph.
