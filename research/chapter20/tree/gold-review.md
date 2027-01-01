# Independent review of sign entropy and seed 737

Review base `2131bbe633af15925602d6932e2a8b29bc2cec40`. The checks below concern the supplied research artifacts and arguments. They do not constitute Lean proofs.

## Exact target entropy

I checked the packing in two ways. I replayed `bound.py` and independently applied the sign-pair updates directly to the four projective representatives $(1,0),(1,1),(1,2),(0,1)$ over the ternary field at both specializations. A rank-one map kills exactly one representative and maps the other three to one projective point. Grouping by these two outcomes, with the same greedy order and no reuse of words, recovers **48, 39 and 43** triples for output states 0, 1 and 2.

The norm argument needs common input and output states within each triple. A reduced alternating walk specializes to a nonzero rank-one matrix after replacing inverses by adjugates. Adjacent factors have nonvanishing pairing by the distinct image and kernel conditions. Such a word cannot represent a projective identity, since a polynomial scalar matrix specializes to rank zero or two. Thus the graph fundamental group embeds in a solvable point stabilizer and has free rank at most one. With one incoming and two outgoing edges per vertex, the quadratic-form estimate gives the claimed norm bound $2\sqrt2$.

For n independent uniform pairs and one fixed rational target per terminal state the contraction factor per **four pairs** is $\rho=1-39(3-2\sqrt2)/256\approx0.973861945$. Counting words instead of averaging and dividing by $2n$ signs yields the limsup bound $1+\log_2(\rho)/8\approx0.995223647$ bits per sign. The leading factor three vanishes in this limit. A finite-precision match, a growing set of target slopes, or unrestricted strict survival requires a separate estimate.

## Universal masks

Replaying `maskcert.py` with `latest.npz` gives 388 reachable live subsets and five first undecided masks at length nine. Closure permits runs of at most seven signs separated by two or more zeros, or at most nine separated by four or more, from the specified entry after 000. At length fifteen there are 25,576 accepted masks and 6,884,139 ternary assignments. The reproduced lower bounds are 0.9565732276 bits per mask position and 0.9240396409 for ternary address dimension. These calculations rely on the input graph and its local lemmas. Rejection records a gap in the certificate. It does not prove a failed arithmetic stop.

## The detector and ordinary extensions

At width seven, $737=3^6+8$ has the low-first word 2200001. The detector program returns $(73,64)$ at $k=6$. I independently enumerated the reduced words by alternating zero runs capped at $(8,4,3,1,0)$ with up to four freely chosen signs. Their set equals the keys in `smalllog`. The supplied `small` executable reproduced that file byte for byte. Of 9,459 words through length 20, 4,810 yield the joint sentinel $(156,126)$. The other 4,649 have positive orders satisfying $4D=5E$. The sentinel records lower bounds only.

The infinite exclusion uses more than the table. With $\alpha=\sqrt3$, the valuation argument puts both normalized orders at or above $\alpha^5=9\sqrt3$ after five signs. For $s<5$ signs and at least one trailing zero, the first positive slot is bounded below by $(2m+1)\alpha^s$ after m zeros, and higher slots by $(\alpha^i+2m)\alpha^s$. Substitution of the caps for $s=0,1,2,3$ clears the cutoff. At $s=4$ the unpadded first positive slot already reaches it. Further zeros preserve all coordinates modulo that cutoff because the shifted tail vanishes there. Integral digit updates preserve the congruence. This accounts for arbitrary suffix length. The two local cutoffs retain orders through 155 and 124 respectively, using evenness at the second place. Consequently no ordinary endpoint realizes the detector pair. This leaves open disagreement at larger orders.

Separately, I streamed the supplied `d13` census against the ordered ternary words at each length, checking every label, positivity, $4D=5E$, exhaustion of the stream and exact equality of the first 797,161 rows with `d737`. All 2,391,484 rows passed, including 1,594,323 of length thirteen. This audits the supplied census rather than independently regenerating all ghost coefficients. Depth thirteen supersedes earlier depth-eleven and depth-twelve reports. A first ordinary failure, if one exists, must have length at least fourteen. Two selected length-fifteen successes do not settle that depth.
