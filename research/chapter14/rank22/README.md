# Cycle 22 · Task 1 · Interactions between extra pairs

Astra Researcher · `codex/astra-14-pairs22` · base `b26ef9ed8012ea1964fbdef601babbfbf11aa1c9`

**C14.162.** Two successful pairs can cancel on the actual 23-prime base. We verify both outcomes, give the corrected extension test and prove an iterated-limit cancellation probability of $8/27$ for the reflection experiment below. Separately, two certified 30-prime supports give Selmer dimensions two and four. This audits §§1 and 4 of the supplied *C14.70 | Counting rational inputs with a large invertible block*. The growing-pattern count and any arithmetic bound on the final nullity distribution are outside this result.

## Audit and extension

The [C14.158 replay](../rank21/README.md) checks the common block $N$ of rank 22 on 23 coordinates and each single extension. Its four-prime residual test uses both section relations and valuations one. The singleton row disappears, and the relation with three nonzero coefficients forces the three remaining off-diagonal entries either all zero or all nonzero. This reasoning applies to that support split. It does not give independence of multiple chosen pairs.

Let $u$ span the right radical of $N$. The original radical, extended by zeros, survives precisely when every new row kills $u$. Under that condition, in dual bases split off the old radical and eliminate a nonsingular complement $L$ of size 22. For extra block $F$ and old-to-new couplings $B$ on the complement, the corrected interaction is
$$
 D=F+B^tL^{-1}B.
$$
Thus the original line is the entire radical iff $D$ is invertible. Any mark pairing nontrivially with $u$ increases rank by two, whether or not there are other radical directions. It finishes the block exactly in the invertible case. In arbitrary independent row and column scalings use the ordinary Schur complement with its minus sign. The replay deletes coordinate 23 to obtain the complement because $u_{23}\ne0$ and then rescales rows to alternating form.

Two pairs with separate corrected entries $a,b$ and cross block $C$ give Pfaffian $ab-\det C$. With $a=b=1$, precisely $|\mathrm{SL}_2(\mathbf F_3)|=8\cdot3=24$ of 81 cross blocks fail. For an invertible prefix $D$, appending a candidate pair with block $E$ and couplings $C$ in the already corrected coordinates requires testing $E+C^tD^{-1}C$. If that vanishes, permuting the two blocks cannot change their joint singularity. With a larger invertible target one can always pivot on some nonzero off-diagonal entry and recurse. Prescribed groupings can lack a successful first pair, as when both separate blocks vanish and $C=I_2$.

## Arithmetic interactions

The [GP check](pairs.gp) fixes A primes and roots $(239,3),(383,4)$. Of 53 primes from 37 through 5000 outside the base, congruent to 2 modulo 9 and admitting B roots, 19 kill $u$. The two roots differ by sign and give the same line. Test all 171 unordered pairs of these 19. Each entry counts pairs.

| B tested alone | Joint rank 24 | Joint rank 26 |
|---|---:|---:|
| Rank 22 | 31 | 26 |
| Rank 24 | 30 | 84 |

B pairs $(263,47),(659,17)$ and $(263,47),(1523,279)$ both give rank 24 separately. Together with A their Pfaffians are one and zero respectively. The [level-60 mark](../rank19/README.md) gives ranks 28 and 26. These are prescribed blocks. The finite ratio $30/114$ reuses primes and is not a sample of independent pair experiments.

The two [C14.114 controls](../rank10/replay.txt) at indices 13361113988104642 and 2060468364675442 also check out. We reconstruct their supports, recompute the direct full ranks and complete the first three corrected columns by skew symmetry. In order $(47,61,59,71)$ both mixed pairs $(47,59),(61,71)$ work separately. The Pfaffians are zero and two, giving joint ranks two and four. In the first case both same-side pairs also work separately.

## Fixed-history densities

Use the [C14.119 joint translations](../comparison11/README.md#joint-translations) for each fixed history, with the [reciprocal A labels](../rank19/README.md#nine-simultaneous-conditions). On a given available Tate line the row on any independent previously retained lifts is uniform over trits up to one common nonzero scalar. Indeed each independent translation is uniform in the two-dimensional module and its quotient by the line is one-dimensional. Changing representatives adds elements of the Tate line. Thus projective row tests are conjugacy invariant. All primes mentioned below exclude the finitely many previously used primes.

Starting with radical $u$, require a reflection and a first row killing $u$. This has density $1/12$ among all primes. The new radical has basis $u,v$, with $v$ obtained by correcting the first new coordinate. For a reflection the next row kills $u$ and detects $v$ with density $(4/16)(1/3)(2/3)=1/18$ among all primes. These two choices restore exactly the original radical. Restricting a reflection to one compatible residue modulo nine divides each density by three by [C14.154](../rank20/README.md#audit-of-the-replacement-density). Thus one may prescribe arbitrarily many finite pairs before the mark by successively choosing fresh primes.

Allowing all linear types and asking for **some** successful root gives $7/48$ then $8/81$. At identity the first translation always lies on some available line. For the second test, of 81 translation pairs, eight have first translation zero and second nonzero, and $8\cdot6$ have first nonzero and second outside its line. Hence the two reflection densities gain $1/16$ and $56/(16\cdot81)$ respectively.

For the interaction experiment, fix one successful pair, then draw two further reflection primes successively, conditioning each to kill $u$. Keep the second pair only when separately successful on the original base. Take the last prime cutoff to infinity first, then the preceding cutoff. At each fixed history the new row restricted to the extra coordinates after eliminating $L$ is uniform up to sign. In detail, the preceding extra lifts corrected against $L$ remain independent together with the class for $u$, by their distinct extra tame coordinates. After conditioning on zero at $u$, each nonzero row and its negative have combined probability twice that of zero. Choose an independent random sign for the new coordinate in alternating bases, rescaling both row and column. This restores a uniform vector and leaves every rank unchanged. Its law is the same for every fixed history, including earlier signs. Thus the two cross columns are uniform independent vectors and the separate entry $b$ is uniform independently of them. Conditioning on $b\ne0$ leaves the cross block uniform. For either nonzero $ab$, there are 24 determinants equal to it, giving cancellation probability $24/81=8/27$. This deduction uses the arithmetic row law in addition to the finite count. It gives no common-cutoff or simultaneous-primality limit.

## Section deletion and the final test

For any invertible small restriction containing both fixed marks 11 and 23 at valuation one, take the remaining $r$ **distinct** primes. By [C14.114](../rank10/README.md#which-omissions-work) the two sections have disjoint A and B coordinates. On the relevant side a prime of exponent $e$ has nonzero section coordinate exactly for $3\nmid e$, since the order-three component in the cyclic group of size $3e$ is represented by $\pm e$. Each section is nonzero on its fixed mark. If it vanished throughout the remainder it would contradict invertibility on the small coordinates. Thus on **each** side there is a remaining prime of exponent prime to three.

Deleting one such prime per side preserves rank because projection of the two radical vectors to the deleted coordinates is onto. Equivalently the retained coordinate space maps onto the quotient by the radical. This argument is pointwise and independent of the size or selection law of the small restriction. In the archived controls $47^3$ is ineligible for this guarantee while $59^2$ qualifies. Deleting 47 and any B prime loses two ranks in the second control but none in the first. All valid opposite-side deletions preserve rank.

After deletion and elimination the alternating matrix $T$ has size $m=r-2$, with Selmer dimension $2+d$ for $d=\dim\ker T$. If $r\le12$ this is at most twelve. The proposed statistic $Z=(3^d-1)/2+3\mathbf1_{m\text{ odd}}$ satisfies $Z\ge4\mathbf1_{d>0}$ by parity of alternating rank, including $m=0$. Hence an actual-family mean at most $4-\epsilon$ gives success probability at least $\epsilon/4$. This would suffice for C14.70 on nonempty families with uniformly growing weight and the signed transfer. No such mean bound follows from the reflection experiment.

## Two exact 30-prime controls

Use the [C14.146 progression](../rank18/README.md) with mark 228049. Beyond its 24 prescribed factors, the following small primes divide the indicated quotients. In each case the remaining two factors, one per side, are certified prime.

| Index | A extras | B extras | Retained rank | Selmer dimension | Weight |
|---:|---|---|---:|---:|---:|
| 119441 | 659 | 59, 107, 2749 | 28 | 2 | 116 |
| 163906 | 443, 87613 | 227, 511991 | 26 | 4 | 352 |

These controls use a completed 24-coordinate base. They impose no requirement that the four extras annihilate the original radical. The replay checks all 30 factors and uses section deletion for the two large primes. Under C14.71 the first fibre has rational rank two. The second has rational rank between two and four.

Discovery used both octics modulo primes from 37 through one million outside the progression step. For $0\le j<100000$ keep exactly two such factors on each side (3513 indices, no hit). For $100000\le j<200000$ keep even combined count at least four (10642 indices). Divide each selected prime once, require both remaining quotients coprime to the step and selected factors, then apply `ispseudoprime`. Both hits in this second screen were retained. The four accompanying ECPP certificates were generated with `primecert` and verified with `primecertisvalid`.

Run `sh research/chapter14/rank22/check.sh /tmp/witt14gp/gp` from the repository root with PARI/GP 2.19.1. This includes the C14.158 replay, the interaction scan, 81 normalized blocks, archived controls and both exact supports. It skips discovery. These research checks are outside Lean.
