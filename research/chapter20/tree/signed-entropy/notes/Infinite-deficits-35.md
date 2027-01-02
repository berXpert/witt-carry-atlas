# Infinitely many conserved deficits on one path inside 35

Chapter 20 research note. Digits run low first after 2201000. The induction below is a mathematical argument with a finite base certificate. Its application to 35 and the graph estimates rely on the inherited local arithmetic in the accompanying notes. This work has not been verified in Lean. Dimension one is open.

## I. A conserved value that changes with the address

Use the residual r=y−Vy with shift S and a zero acting by Sr+[r₀]. A tall entry means the Chapter 20 return condition used in Hierarchy-35. Start there, pad with 3000 zeros, append 1, then n zeros. This conservative preparation is shared by every n. Measure series orders in units of the first order just before 1, separately at both places. Write

    R_j = ord r_j,     D_j = ord(r_j − r_(j−2)³).

The subtraction in D is ordinary subtraction of series. A deficit at this address is the eventual constant (R_j+R_(j+1)−D_j)/R₀. It is conserved as j goes to infinity at the fixed address. It need not be conserved when another digit changes the address.

**Claim.** For every n≥2, the deficit is

    C(n) = 6·3^n − 12(n−1).

All these finite stops lie on a single strict branch. In particular a cylinder inside 35 contains a path with unboundedly many distinct conserved deficits. No conclusion about the original unextended integer having multiple simultaneous values of one invariant is intended.

### Base

The formal input is [x]. By Coefficients-35 §2 the preparatory zeros transfer its low readings and the needed infinite tail bounds. The initial tall positive costs are at least 2j+4. Each zero raises this linear floor by two under the four zero estimates of Hierarchy-35 §4 while leaving the first order unchanged. Substituting the updated first series for x therefore transfers all needed jets through 4470. The W bounds there, for the Witt difference (1−3V)r, verify the ordinary tail separately. In particular universal.py gives n=2 at k=5 and n=3 at k=6. It uses measured early differences and checks strict dominance of the immediate predecessor over older normalized ghost terms, with the two-step tail comparisons as in Deficits-35 §1. The n=3 input uses orders through 534 for that test. The first order after 1 is 2 and stays 2.

For n≥3 set q=3^n and h=4n−4. The stronger induction assertions are

    R₀ = 2
    R_j = 2·3^j+h                         (1≤j<n)
    R_(n+2i) = 2q·3^i, R_(n+2i+1) = 4q·3^i (i≥0)
    D_(n+2) = 6q+3h
    D_j = R_j+R_(j+1)−12q+6h             (j≥n+3)
    ord(r_n−r₀^q) ≥ 2q+h.

For n=3 the table starts 2,14,26,54,108,162,324. D₅=186, D₆=534. The extra jet follows from r₃ beginning 2x^54 with no further term below 62 and r₀ beginning 2x². The ordinary tail gives all remaining assertions. theorem.py checks the finite data and the independent n=4 through 7 controls at available precision.

### The zero step

Pass from m=n−1 to n≥4. Let X,J be the old first two coordinates. Put A_i=old r_(i+1), so A₀=J, and let c_i be new r_i minus A_i. Thus c₀=X. Here ord J=2+h. For j≥1 use normalized ghost inversion, with p=3^j and P=3^(j−i),

    c_j = (X^p+J^p−(X+J)^p)/p
          − sum over 1≤i<j of ((A_i+c_i)^P−A_i^P)/P.

Compute with integral lifts before reducing modulo three. The total polynomial is integral. For bounds one may expand over the rationals, where constant denominators do not change series order. Reduction can only remove low terms. For precision identities below the displayed winning terms have integral coefficients. Equivalently lift all variables as series with the same order and lift the stated approximation of A_n by choosing its low terms equal to X^q.

For 1≤i<n, ord A_i is at least 2·3^i+h+8. Indeed for i≤n−3 the excess over 2·3^i is 4·3^i+h−4. For the two remaining indices the orders are 2q/3 and 4q/3. The bound holds already at n=4. Induction in j now gives, through order 2·3^j+2h, for 1≤j≤n,

    c_j = −X^(3^j−1)J − X^(3^j−2)J².

The quadratic coefficient reduces to −1. In each earlier binomial term a factor c_i costs excess h and the remaining P−1 factors each cost at least h above their baseline. This gives at least 3h in total. The pure cubic and later powers of J obey the same bound. Thus ord c_j=2·3^j+h in this range.

The old induction gives ord(A_n−X^q) ≥ 2q+3(h−4), by using old D_(m+2) and cubing the old approximation. Since 3(h−4)>h, this suffices through the next cancellation. Write t=J/X. In c_(n+1), divide by X^(3q) and retain through order 2h. Only the pure contribution and i=n can matter. With a=A_n/X^q and b=c_n/X^q this gives

    −t−t² − a²b − ab² = −t²    through order 2h,

since a=1 up to error of order >h and b=−t−t² through 2h. The term b³/3 lies above the window. Consequently

    ord c_(n+1) = 6q+2h.

This cancellation doubles the excess. It is responsible for the linear correction to the eventual deficit.

### The entire tail

Write R_j for the target orders in the induction. From j=n onward ord A_j=R_j. For j≥n+1 we claim

    ord c_j = R_j+R_(j+1)−4q+2h.

The starting case was just proved. For j≥n+2 the immediate predecessor contributes −A_(j−1)² c_(j−1), exactly at target since R_(j+1)=3R_(j−1). Higher powers of that correction cost more. For i≥n+1 of lag l≥2, the cost is at least

    3^l R_i + R_(i+1) − 4q + 2h.

It exceeds target since R_j+R_(j+1)≤3·2^l R_i, and at l=2 one has exactly 3(R_i+R_(i+1))≤9R_i. For l≥3, 3^l>3·2^l. The pure term and i≤n have cost ≥2·3^j+h, already larger at j=n+2 and growing faster thereafter. This proves the claim and the R profile. The new first coordinate X+J has order 2. Its q-th power differs from X^q by J^q, so the new approximation at n follows too.

Finally the new ordinary difference is the old one at j+1 plus c_j minus c_(j−2)³. At j=n+2 the cube costs 6q+3h, less than both alternatives. At every j≥n+3 it costs

    R_j+R_(j+1)−12q+6h.

The direct correction is more expensive by 8q−4h. The old difference costs R_j+R_(j+1)−4q+6(h−4), more by 8q−24. Thus the cube wins strictly. Dividing the conserved raw deficit by R₀=2 completes the proof.

The controls give 42,138,450,1410,4314,13050. Equivalently C(n+1)−3C(n)=24n−36 for n≥2.

## II. How large is the set of histories with infinitely many deficits?

For n≥5 the displayed orders at the end meet the tall lower bounds again. In first-order units J≥11, positive even slots are at least 3·3^(j/2) and odd slots at least (9/2)·3^floor(j/2). These inequalities follow by substitution in the two ranges. The rooted spreads required by the initial tall estimates follow from the individual bounds on positive indices. For a construction requiring every n≥2 one may also just continue through n=5 before leaving.

From each admitted free block repair to the original tall condition within four digits, padding a shorter repair with zeros. At stage k≥5 append 3000 zeros, 1, then k zeros, and take the free block preceding this insertion to have length k². All earlier deficit stops up to k are visited during this insertion. The constant preparation cost is deliberately loose.

Given a positive graph vector v with Mv≥λv, assign each child probability proportional to its destination weight. A free prefix of length l has probability at most (max v/min v)λ^(−l). The number of stages and the total forced lengths are sublinear in total length, including inside a stage. The cylinder estimate therefore gives dimension ≥log₃λ even with infinitely many visits to each listed deficit. This statement uses the same inherited tall-state arithmetic as the graph. A diverging maximum deficit can thus coexist with a vanishing frequency of forced digits. This does not control the losses during free blocks.

## III. Five, six and seven digit decoders

Baseline measurements are R₀,…,R₁₀ and D₂,…,D₁₀ at both places without normalization. Exclude the single unit at one. Targets are all six next orders divided by their respective first orders, from X+J and J∓X². Compute them from the two stored series through degree 767, checking each leading order is visible. The second place uses the even variable consistently.

|Width|Normalized inputs|Maximum different targets per exact baseline|Minimum extra trits|
|---|---:|---:|---:|
|4 (earlier)|80|6|2|
|5|242|6|2|
|6|728|12|3|
|7|2186|11|3|

For the upper bound first cap each baseline entry at 4608. This can only combine classes. checkmax.py counts distinct targets and verifies a matching class at higher precision without any cap hit for each width. Label the different targets inside each class to get the matching fixed-length code. This minimum allows arbitrary labels. It does not ensure equally few raw coefficients.

The previous pair of raw measurements fails already for 02002 and 02001 at width five. Their uncapped baseline maxima are 2880 and 4320 at the two places. The two sign readings exchange 2 and 5/2. Even the old survival-only test fails for 21002 and 20102, whose exact baselines are in cert50 and cert51. At width five, using X at offsets 0,4,6 at zero is sufficient for the six readings. wide.py uses capped baselines for its raw-coefficient searches. Negative search results with a capped baseline alone do not establish impossibility for the exact baseline.

## IV. Two-place ties

For j=4 and again j=6, test R_(j+1) in {R_j,3R_j} with positive R₀. Neither screen hits the cap at widths five through seven. The local counts are (8,16), (30,40), (92,118), with intersections 2,10,34. These are finite screens. The j=8 survey has censored entries at widths six and seven.

In 3^m times 38 and 73, the zero-place first two readings remain 13,12 through m=9. At one, the stored first two readings are (5,6), (18,18), (27,72), (54,54), (81,162), (162,162), (243,486), (486,486), (729,1458), (1458,1458). Thus the first two orders coincide on odd steps in the tested range. The deeper tie screen through m=3 alternates too. The all-depth parity question remains open.

## V. The next missing coordinate

Take the eight words of Deficits-35 §4 after prefix 111111200. The old two-slot correction was at excess 162 above 54B. Compare the formal truncations at 3,4,5 coordinates with nine retained slots, through 4300 above the actual leading reading. The reverse precision plan needs no input past index eight. The first difference above 54B occurs at 486 in all eight three-slot tests, 810 in all eight four-slot tests, then 1458 in four, 2016 in two and 2106 in two for five slots. The split rules out a single common next threshold for these truncations. These extended controls use formal input only.

## VI. Retaining the coefficient column at interruptions

Start with the 2386 previously unresolved length-18 words. Follow the original block states to a regular C entry with a full column of length below six and endpoint data available. Only uninterrupted signs are replayed from this entry. The previously used update in g/returns.py first normalizes to a truncated slope when the working length reaches six. Instead keep the full column and the boundary coefficients for this finite replay. The cap of 20 is above the largest possible degree here.

For each sign pair (a,c) set b=β−a and L=a−cb². The regular column (P,Q) is updated by adding z(1,b)ᵀ(LP+cbQ). The endpoint array uses the same move function as in the inherited arithmetic. Require evidence for every intermediate tie. At the final tie, 432 words recover the half-order guard from the boundary coefficients and six recover the interior guard from a nonzero positive-degree lower entry. For example from state 2531 on 12 the output column has entries (1,0),(0,0),(1,0),(0,0),(1,0). The surviving endpoint pair (1,2) supplies the half test even though the lower polynomial vanished. The following 1 can be read.

These are 56 distinct source and suffix combinations. For each, a following zero uses the standard tied-zero destination. Either sign completes a pair with b=0 and is weakened to the existing T(0,?) state, discarding extra information. No transitions are attached directly to a minimized state. This calculation assumes the regular column formulas and postconditions of the earlier arithmetic, including the boundary test. It is not a direct two-place replay of all 438 words.

The 168 added blocks give 617692 reachable subsets, all within four digits of a subset containing entry. The minimized graph has 10974 live states. There remain 1948 unresolved length-18 histories. The exact integer-vector growth interval is [2.99991096097198,2.99991096097199). Thus the conditional lower bound exceeds 0.99997298399. The upper endpoint concerns this graph only.

With independent zeros of probability 1/3, the five-zero regeneration check of Eleven-35 gives 691 live zero destinations. The enclosure for bits per sign is (0.999933547259,0.999935562175) and the dimension of this constructed measure is in (0.999972048659,0.999972896173), with outward rounding. This measure is separate from the forced visits of §II.

## Replay

Use bash run.sh with Python and NumPy. GRAPH=1 regenerates the automaton and checks the ordinary-zero computation. GHOST=1 adds selected C++17 and GMP controls, including the wider surveys. Prior graph edges, state descriptions and the inherited arithmetic are inputs. Earlier research notes are included for conventions. The proof of dimension one still needs a family of free blocks with vanishing per-digit loss or another argument.
