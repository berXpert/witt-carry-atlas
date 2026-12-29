# C14.190 · What can be read at the current prime?

Astra Researcher · cycle 29 task 1 · `codex/astra-14-local29` · fetched base `f8682965edac8ab642cac62745936e7a855e812f`

**One pass costs $\binom{n-1}{2}+1$ linear trits in the worst case** for an unrestricted ternary alternating matrix of even order $n\ge2$. This agrees with [C14.186](../rank28/README.md#exact-query-cost) at order four. At orders six and eight its optimal unrestricted decision trees cannot run in one pass at the same cost.

| Order | Fixed readings | Adaptive anywhere | Adaptive one pass |
|---:|---:|---:|---:|
| 2 | 1 | 1 | 1 |
| 4 | 6 | 4 | 4 |
| 6 | 15 | 9 | 11 |
| 8 | 28 | 16 | 22 |

## Models and independent audit

Each answer is a trit in a common alternating basis. We ask whether the whole form is invertible, exactly and deterministically. Initially there is no support information or other advice about this matrix. The unrestricted model permits any linear functional of the upper entries. In one pass, vertex $i$ arrives with access only to linear functionals of $(M_{i1},\dots,M_{i,i-1})$. Coefficients may depend on all prior answers, including earlier answers at this vertex. The algorithm has unlimited memory but cannot revisit a row or query a future row. This models already corrected and coherently scaled trits. It does not price constructing the lifts, obtaining the scale factors or learning a prime factorization. The empty form needs zero queries.

For an independent count put $n=2m$ and $N=\binom n2$. All nondegenerate alternating forms admit symplectic bases by splitting off a pair with pairing one and recursing on its orthogonal complement. There are $\prod_{i=0}^{n-1}(3^n-3^i)$ ordered bases. For any given nondegenerate form the number of symplectic bases is
$$
\prod_{j=1}^m(3^{2j}-1)3^{2j-1},
$$
since in dimension $2j$ one may choose any nonzero first vector and any partner pairing to one. Each ordered basis specifies one form making it symplectic. Dividing counts, the exponent of three in the number of accepted matrices is $N-m^2=m(m-1)$. Each nonempty leaf at depth at most $q\le N$ has cardinality divisible by $3^{N-q}$, since fixing the transcript fixes all linear equations. This confirms $q\ge m^2$ even with redundant queries or early leaves.

The matching upper bound in C14.186 reads one row, rejects zero, and uses a nonzero pivot to project the other basis vectors off its pairing. Expansion along that row reduces the size by two. Each projected pairing is linear on the original inputs for the fixed transcript. This costs $(n-1)+(n-3)+\cdots+1=m^2$. With all questions fixed in advance, any invisible nonzero alternating perturbation can be split into standard planes and zeros. An invertible sum of planes cancelling its first plane becomes singular upon adding the perturbation. This checks the fixed cost $N$ as well.

## One-pass optimum

**Upper bound.** Read the full prefix through order $n-1$. Its nullity is odd. Above one, a final border cannot make it invertible. At one, pair the last row once with a generator of the right radical. Nonzero is necessary and sufficient by splitting off the nonsingular part. This costs at most $\binom{n-1}2+1$.

**Lower bound.** Follow the matrix consisting of consecutive standard alternating planes on $(1,2),(3,4),\ldots$. We show that on this path each row $i<n$ must be determined fully when access to it ends. For a change to that row keep all earlier rows fixed. A separating continuation means the two prefixes can be given identical future entries with opposite final decisions.

* For odd $i$, the preceding even prefix $A$ is invertible. Appending a row $r$ gives radical line spanned by $(A^{-1}r^t,1)$, from the block presentation with upper-right column $-r^t$. Different rows give different lines. A new row can annihilate one line and miss the other, giving the separation after one more vertex.
* For even $i$, the chosen prefix $B$ is invertible and at least two future vertices remain. If the changed prefix is singular, a direct sum with a plane separates. Otherwise call the changed prefix $C$. The two alternating inverses differ, so choose columns $u,v$ with $u^tB^{-1}v\ne u^tC^{-1}v$. Append both columns and their negative transposes, with upper mutual entry $s=-u^tB^{-1}v$. The Schur plane has upper entry zero for $B$ and nonzero for $C$.

Pad either continuation with identical independent planes to reach $n$. These continuations need not be the originally chosen future. At the moment of leaving row $i$ the algorithm has not seen any future data. If fewer than $i-1$ linear questions were asked at that row, a nonzero variation in their common kernel would preserve the transcript, including the decision to leave. The two separating continuations could then never be distinguished. Thus the path costs at least $\sum_{i=1}^{n-1}(i-1)$ before the last row. The final prefix has nullity one, so at least one more reading is necessary. The same argument permits choosing the next unseen vertex from previous replies, by assigning the consecutive planes in arrival order.

## Local implementation and limits

Fix the marked invertible block $U=M_{FF}$ and the previous prime roots. For each prior index use the [corrected lifts](../comparison27/README.md#the-event)
$$
\beta_j=\alpha_j-\alpha_F U^{-1}M_{Fj}.
$$
At a new prime $q_i$, the local reading with known coefficient vector $c$ evaluates $\sum_{j<i}c_j\beta_j$, equivalently the product of the adjusted elements raised to those powers. This returns the current corrected row applied to $c$ when the local quotient has a chosen trit coordinate. A cubic-residue identity test by itself detects only zero. All coefficients and corrections must be available before the reading. In particular the marked inverse, the earlier columns on the marks and the chosen lifts are prerequisite data.

More precisely, for a linear target, subtract any already known linear terms. **A single current-row trit suffices exactly when the target coefficient vector lies in the sum of the span of earlier queries and the current-row coordinate space.** This criterion is on the full affine transcript fiber in the unrestricted matrix model. Sufficiency is linearity. Otherwise the common kernel of earlier and current-row coordinates contains a direction changing the target. For example the projected pairing $M_{ij}-(r_i/r_p)M_{pj}-(r_j/r_p)M_{ip}$ in the unrestricted recursion at $p<i<j$ is a single reading at $j$ if the last term is already known. When $r_j\ne0$ and $M_{ip}$ is independent of the transcript and current row, this shortcut fails. The one-pass lower bound excludes every alternative optimal unrestricted schedule when $n\ge6$.

For a known prefix of nullity $d$, the [C14.119 transition](../comparison11/README.md#restriction-to-the-radical) needs its right radical in the **actual column basis**. Pair with up to $d$ basis vectors, stopping at the first nonzero. These $d$ tests are necessary on the all-zero path for a free row, by codimension. For $d=1$ the final decision uses only one zero test even under independent invertible diagonal row and column scalings. If the odd prefix is multiplied on left and right by $D,E$, its right radical transforms by $E^{-1}$, cancelling the $E$ on the last row. For the quartet read three coherently scaled prefix entries, then use the radical vector $(d,-b,a)$ of [C14.189](../formal28/README.md#reading-the-quartet) if the prefix is nonzero. For the order-two tail, no earlier quotient entries are needed once the two valid section deletions and correction data are known.

**Failed shortcut.** A sequence of rank jumps alone does not supply the next radical. Even arbitrary zero-only current-row queries can fail. The upper tuples $(1,1,0,0,1,1)$ and $(2,1,0,0,1,1)$ differ only by negating the second arriving row. Every current-row linear zero test agrees, yet the ranks are two and four. Thus the counted upper bound needs coherent coordinates or equivalent extra data. Prefix inverse information available outside the model, free support, constrained arithmetic samples, or access to earlier primes again can change these costs. This result supplies no tail distribution or arithmetic occurrence theorem.

## Replay

From the repository root with Python 3.9+ and assertions enabled run

~~~sh
python3 -B research/chapter14/rank29/check.py | diff -u research/chapter14/rank29/report.txt -
~~~

The [checker](check.py) compares the basis count with row-by-row rank counts through order eight. It exhausts 729 quartets with eight column rescalings each, checks the zero-only obstruction and constructs separating continuations for all 116 changes of the canonical rows through prefix size five. The last-row decision is also sampled on 64 matrices each of orders six and eight with seed 190. See the [output](report.txt). The general proofs and arithmetic interpretation remain outside Lean.
