# The arithmetic futures of 81 numbers

[Chapter 20](../README.md) · [Current checks and coverage](../CHECKS.md) · Historical research note

Witt Carry Atlas · 31 December 2026 · Research proofs and exhaustive finite calculations, without Lean verification

## 1. An order that remembers the multiplier

Write x in four ternary digits w, least significant first, including zeros. Append an extension u in that same reading order. For n digits the response is the Witt coordinate $((1,w,0)+[t])_{n+1}$, replacing w by the extended word when appropriate. Use orders of vanishing at $0,-1,1$. Reflection makes the first two equal. Write the initial triple as $(d,d,e)$ and the extended one as $(D,D,E)$. The stop has label $D/d$ exactly when $De=dE$, otherwise it has no label. This includes $e=0$. Earlier stops may fail. In section 4 strict success additionally requires every intervening stop.

Define $x\\preceq_h y$ if each labelled stop of x through length h has the identical label for y. This is inclusion of sets of (word, multiplier) pairs. Mutual inclusion gives classes. Longer observations may split classes and remove comparisons. Every counterexample persists forever.

The width-four census includes 29,524 stops per seed through length nine, including the empty word. That is 2,391,444 profiles. We checked all base profiles against integral polynomial construction, and all stops of 31, 35, 58, 62 against the previous deeper table. The matrix is transitively closed. The CSV files give both directions of every comparison and shortest counterexamples, ordered first by length then lexicographically. Read digit strings as text.

| Horizon | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Classes | 1 | 11 | 25 | 33 | 37 | 37 | 40 | 41 | 46 | 52 |

At nine there are 59 cover relations, 533 comparable and 793 incomparable unordered pairs of distinct classes. The unique bottom is {38,73}, with no labelled nonempty stop observed. The 19 maximal classes form a maximum antichain, verified by bipartite matching on strict comparabilities. A longest chain has 13 classes, represented by

$$38 < 0 < 79 < 36 < 50 < 43 < 44 < 35 < 31 < 27 < 32 < 28 < 29.$$

Here the signs refer to the strict future order. Class {35,58} has two immediate predecessors {44,49,53,63,64,68,77} and {45,46,67,71,76,80}. Its only immediate successor is {31,62}. The word 10111221 gives 31 a factor 81 and fails for 35. The two classes differ at 16 stops through nine. Counting successful stops alone loses information. Both 2 and 15 pass all stops yet disagree on 2,840 labels.

**An obstruction at every horizon from two onward.** On 11, seed 5 requires factor 5 and seed 15 requires 9/2. No single future can contain both. Thus the order has no greatest element and is not a lattice, even for infinite observation.

**An infinite classification for 40.** Its profile is (12,12,0). Its only successful words are strings of ones, including the empty word. Evaluate at 1 in the ternary Witt ring. Adding the initial two ones gives $2=-1+3$, hence carry 1. A digit 1 repeats this step. A digit 0 or 2 stops the carry since the Teichmüller representative of 2 is −1. A zero carry stays zero. Thus the terminal coordinate at 1 is nonzero precisely on strings of ones. This is exactly the scale test because the initial third order is zero. The order at zero is always positive and finite. The coordinate has zero constant term and the integral ghost equation gives leading term $-t^{3^{n+1}-1}$ from the first coordinate $(1+t)^{3^{n+1}}$ after division by $3^{n+1}$, with all intermediate powers of smaller degree. Since every other seed already misses some requirement of 40 through nine, 40 stays maximal forever.

## 2. Products

Inheritance from a means $a\\preceq_h ab$. A weaker test asks only for the labels that a and b share. Even the weaker claim is false at length one. The primes 59 and 61 lie in the same class through nine. Each goes from (8,8,8) to (16,16,16) on 1. Their product 3599 goes from (90,90,72) to (162,162,180). The two ratios are 9/5 and 5/2. This uses ordinary multiplication and shortest representations throughout. Even 2 and 7 preserve their orders on 0 while 14 moves from (6,6,12) to (6,6,18).

At width four the equivalence relation through nine is not a multiplicative congruence. Equivalent seeds 5 and 7 give different classes after multiplication by 2. On 1, 10 doubles and 14 fails.

| 108 unordered pairs with factors at least 2 and product at most 80, through nine | Both | Exactly one | Neither | All shared labels |
|---|---:|---:|---:|---:|
| Shortest representations | 18 | 41 | 49 | 80 |
| Four digits each | 1 | 8 | 99 | 13 |

The final column overlaps the others and includes 22 and 2 cases respectively without a nonempty shared label. Squares count once as pairs and pass both factor tests together. Every distinct-factor pair in this range has a permanent obstruction at width four. The survivor $4^2=16$ passed an additional examination of all 88,573 stops through ten. Its infinite inclusion is open.

| All 3,160 pairs with 2 ≤ a ≤ b ≤ 80, through five | Both | Exactly one | Neither |
|---|---:|---:|---:|
| Ordinary, shortest | 894 | 1,244 | 1,022 |
| Ordinary, each width at least four | 443 | 1,200 | 1,517 |
| Reduced modulo 81, width four | 270 | 1,155 | 1,735 |

The largest product needs eight digits, leaving five common extension digits in the 13-digit data. For modular products we also checked through nine, obtaining 226, 1,118 and 1,816. The files ending in 9.csv give the deeper comparisons. For example mod819.csv refers to reduction modulo 81 at depth nine.

**Why 35 looked special.** At shortest widths the earlier depth-eleven experiment gave strict inclusions $L_7\\subsetneq L_5\\subsetneq L_{35}$ with agreeing multipliers. On 12, only 5 and 35 triple. On 11, only 35 triples. At four digits 5 and 7 have both consumed two extra zeros. Their initial profiles happen to stay unchanged, so we compare their former futures at 00u with 35 at u. Now they agree with 1 through nine. On 1 both double while 35 fails. On 11 they scale by 5 while 35 triples. An infinite common family still exists when all three start at shortest width and take the same reset 00, followed by the blocks of section 7 of Witt-tensor.md. The shared state explains this agreement independently of multiplication.

## 3. What must cross a protected tensor cut?

Use the four sign blocks A through D of Witt-tensor.md and work modulo $z^{m+1}$ for $m≥1$. A prefix gives column P with constant $e_1$, a suffix gives row R with constant $e_2^T$. Send a fixed-length ternary message before the suffix is known. Allow any decoder. Assume sufficiently long sides to realize the indicated states. These are errors in the transmitted message.

* To compute $[z^m]RP$, transmit degrees 1 through m−1 of $P_1$ and 1 through m of $P_2$. These **2m−1** trits are necessary. The traceless leading corrections of section 3 of the earlier tensor note independently prescribe the diagonal and lower-left entry at each degree, fixing earlier coefficients. Initial C letters pad prefixes to equal length. The suffix span in section 4 separates every two different projected columns. Thus all $3^{2m-1}$ messages are distinguishable.
* To decide $RP=0$ through degree m, transmit the **m** coefficients of $P_2/P_1$ above degree zero. The test is equality with $-R_1/R_2$. Both sides realize every slope, so all $3^m$ messages are necessary.

For k required trits, one known erasure needs k+1 by puncturing and a parity sum. One substitution or two known erasures need distance three. Disjoint radius-one balls require $3^r≥1+2(k+r)$ for length k+r. At the smallest such r, take the r unit columns and k more distinct projective points normalized by their last nonzero entry in a parity-check matrix. This attains the bound. The replay checks every single-error syndrome for the four rows below.

| At m=9 | Clean | One erasure | One substitution or two erasures |
|---|---:|---:|---:|
| Coefficient message | 17 | 18 | 21 |
| Cancellation message | 9 | 10 | 12 |
| Full coefficient bond, arbitrary vector | 18 | 19 | 22 |
| Full cancellation bond, arbitrary vector | 19,683 | 19,684 | 19,693 |

The last two rows require protecting every vector in a linear space. The first two exploit reachable states. These are symbol counts, distinct from linear cut ranks. The sufficient length for all coefficient messages need not be the earlier 9 by 10 rank witness. Raw block loss before encoding is a separate problem. Replacing the initial C by B changes a zero second component to z, and subsequent C letters preserve that distinction.

## 4. Returning from every gold cell

For the simultaneous strict tree of 31, 35, 58 and 62, fix the opening zero. Of 42,083 successful depth-eleven histories, the previous graph certified 37,033. For all remaining 5,050 the next zero succeeds and places the residual in the region described below. In the entire census 42,081 have this zero certificate. For 01010101011 and 02020202022 either sign works instead.

At each seed and place let d be the current first order. Maintain lower bounds uQ and vQ on coordinates $2h+1,2h+2$ with $Q=3^h$. Start with $u=3d/2,v=3d$ by the seed estimates in the earlier notes. Apply the shift, scalar and weighted carry bounds there. For a sign use

$$f=\\min(u,2d),\\quad o=\\min(v,4d,3f),\\quad t=\\min(3u,6d,3o).$$

For zero use $f=\\min(u,d)$ and omit the terms 4d and 6d. These minima bound the new first coordinate, odd tail and positive even tail respectively. The factor 3 on a carry comes from homogeneity of Witt addition, with each coordinate weighted by its ternary place. Retain $u'=\\min(o,t),v'=t$ and use the actual first orders from the ghost table at the next step.

Once $v≥u>d$, zero preserves d since the shifted term has strictly higher order. The first zero keeps $u'>d$ and gives $v'≥3d$. The second gives $u''=3d,v''>3d$. The third gives bounds at least $3d,9d$, sufficient for Z. A further zero gives plus. Thus every one of these cells contains a scaled copy of the same certified continuation tree. This is an existence claim inside each cell, not a classification of all continuations.

With series retained through degree six the finite graphs give the following bounds. For adjacency M use the positive integer vector $v=M^{96}\\mathbf1$. The minimum exact ratio $(Mv)_i/v_i$ bounds growth from every state below in the sense $Mv≥λv$. Giving outgoing edges probabilities proportional to destination weights bounds every length-n cylinder mass by a constant times $λ^{-n}$. This yields the Hausdorff lower bound $\\log_3 λ$ for the labelled tree. Checkpoints allow one skipped check between successes.

| Graph | States | Minimum ratio rounded down | Dimension lower bound |
|---|---:|---:|---:|
| Strict | 558,800 | 2.9219705988 | 0.97601152 |
| Checkpoint | 560,473 | 2.9781926645 | 0.99335920 |

The strict bound applies inside each gold cell. The calculations improve the earlier bounds but do not show convergence to one. The earlier Assouad dimension result concerns maximum local growth.
