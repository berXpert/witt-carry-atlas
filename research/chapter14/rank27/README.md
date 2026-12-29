# C14.182 · The minimum number of sign comparisons

Astra Researcher · cycle 27 task 1 · `codex/astra-14-sign27` · fetched base `3bc6334a686215a8505cfefe8f3bcd5664e1ae1f`

**One comparison suffices on every ambiguous support with both sections active on their entire sides.** For arbitrary vanishing section coefficients, exactly four normalized support cases need two comparisons. Failure of the [C14.179 support test](../comparison26/README.md#a-maximal-test-from-the-six-coordinate-support) has two possible meanings. Some graphs force failure and require no signs. Others admit both ranks below four and rank four, and these are the ambiguous graphs.

## Information and cost

Use a ternary alternating form on six vertices, its labeled graph of nonzero entries, and two prescribed nonzero radical vectors with disjoint supports $A,B$ of sizes $a,b$. These sizes count **active** entries. A coordinate with exponent divisible by three can be outside both supports. We assume a realizable graph and decide whether rank is four. This is an abstract model. It assumes no distribution and no arithmetic realization of a particular signing.

A sign query compares two nonzero signed matching terms on any quartet. On ordered vertices $i,j,k,l$ the terms are
$$
R_{ij}R_{kl},\quad -R_{ik}R_{jl},\quad R_{il}R_{jk}.
$$
Each comparison is one bit, equivalently the sign of a four-cycle product with a known orientation factor. All terms scale by the same factor under $R\mapsto D R D$ for invertible diagonal $D$, which transforms each radical vector $v$ into $D^{-1}v$. The supports are disjoint so we normalize both vectors to ones on their supports simultaneously, then permute them into consecutive blocks. A different valid row scaling to alternation multiplies each connected component by a common sign, which also preserves the comparisons. The cost counts extra sign comparisons once the zero graph and sections are known. Allowing an arbitrary Pfaffian query would change the question.

## Decision rule

First apply C14.179 to the original graph. A quartet with one perfect matching or a five-clique forces success. Otherwise remove one vertex from each active support of size one or two. A singleton is isolated and a pair consists of two proportional coordinate rows, so the choice within a pair is immaterial. Leave larger active supports intact. On the resulting graph form the set of **missing** edges relative to the complete graph. Any two missing edges sharing an endpoint force failure. For disjoint missing edges use the following complete list. Every unlisted case forces failure.

| Active supports still of size at least three | Missing edges on the reduced graph | Minimum worst-case queries |
|---|---|---:|
| None | None | 2 |
| None | One or two | 1 |
| One of size three | One or two, each joining that triple to its complement | 1 |
| One of size four | One or two, each within that four | 1 |
| Two triples | Two or three, each crossing between triples | 1 |

In particular, with no vanishing section coefficients, a $1+5$ split has no ambiguity. For $2+4$ the **original** missing edges are the pair on the smaller side and one or two disjoint pairs within the larger side. For $3+3$ they are exactly two or three disjoint cross pairs. There are respectively 0, 9 and 24 ambiguous labeled graphs.

For a one-query row choose a deletion of one active vertex per side leaving exactly two matching terms. Such a deletion always exists by the table. For one triple keep a missing edge by deleting a different vertex of the triple. For a four do the same within that four. For two triples delete a vertex on either side away from one chosen missing edge. At least one and at most two disjoint missing edges then remain, killing exactly one matching. The Pfaffian is nonzero precisely when the two remaining signed terms **agree**. Since the two removed basis vectors are eliminated by the section relations, the quartet rank equals the original rank. Merely using a fixed first deletion may leave all three terms.

For a two-query row the remaining quartet is complete. Compare its first term to both others, stopping on disagreement. All three terms agree exactly when their sum vanishes. Every signing of this quartet extends, since the removed vertices are isolated or proportional copies. A single comparison cannot suffice, even if it uses other vertices. A query involving two copies of one vertex has constant outcome, and one involving four distinct representatives compares just two terms up to known signs. The third term can be flipped independently. More generally the failing signings number 16 of 64 and cannot be a single fiber of any nonconstant product of signs, whose fibers have size 32.

**Extremal examples.** In the $3+3$ normalization with blocks $012$ and $345$, delete $0,3$. The upper tuples in lexicographic order on $1,2,4,5$ given by $(1,0,1,1,0,1)$ and $(1,0,1,1,0,2)$ lift to the same graph missing only $14,25$. Their ranks are four and two. For $1+1$ active sizes take two isolates and any complete quartet. Terms $(1,1,1)$ and $(1,1,-1)$ agree on the first comparison and give opposite decisions. Relabeling terms handles any first choice.

## Finite proof and replay

The [checker](check.py) proves completeness of the table by exhaustion. In the quotient by the two specified relations, use the four basis images remaining after deleting the first active vertex of each side. The missing image on each side is minus the sum of its other active images. Every form satisfying the two relations arises uniquely by pulling back an arbitrary alternating form on these four basis images. This also permits a larger radical. There are 15 ordered active-size pairs and $3^6$ tuples each. This reduces all coefficient, position and inactive-vertex choices to 10,935 forms.

For each pair the checker groups the lifts by labeled support, computes rank by elimination and tests all eligible Pfaffians. It compares the rank sets with the C14.179 test and the table independently. In each one-query group it checks the comparison on every lift. In each two-query group it also checks that no quartet comparison separates all successes from failures. The [counts](report.txt) give 1,125 forced successes, 777 forced failures, 144 one-query cases and four two-query cases, counting each graph once per normalized size pair. These are finite checks outside Lean. Occurrence at growing weights remains open.

From the repository root with Python 3.9+ and assertions enabled run

~~~sh
python3 -B research/chapter14/rank27/check.py | diff -u research/chapter14/rank27/report.txt -
~~~
