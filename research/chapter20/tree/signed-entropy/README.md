# How much can 35 forget and still keep going?

**[Later results](../forced-futures/README.md)** extend the coefficient recurrence, bound the signed exponent using two derivatives and revisit the 624 universal omissions below.

[Chapter 20](../../README.md) · [Tree](../README.md) · [Next experiments](../../ROADMAP.md) · [Replay](CHECKS.md) · [Formalization](lean-handoff.md)

The four low ternary digits of 35, read from the units end, are `2201`. Append `000` and read a continuation one trit at a time. At every prefix compare the two local orders, normalized by 10 at zero and 8 at one. The strict tree keeps a history only while they agree at every stop. Each further digit divides cylinder diameter by three. See the [entrance and local arithmetic](../astra-zero-memory/arithmetic.md).

**Dimension one remains open.** The latest graph gives $0.99997312198 < \dim_H S_{35} \le 1$ conditional on the entrance, local order and contact arguments, intermediate stops and returns. The spectral inequalities are finite integer checks. A missing edge leaves the arithmetic undecided.

## One coefficient, two scales

Append `001` to each sign word. For the resulting first two formal residual series $X,J$, put $D=(J-X^2)^2+X^5$.

| Generation | Low digits before 001 | Integer | Initial term of D |
|---:|---|---:|---:|
| 0 | 11 | 4 | $-x^{53}$ |
| 1 | 1222 | 79 | $x^{159}$ |
| 2 | 112221 | 481 | $-x^{477}$ |
| 3 | 11222222 | 6,556 | $x^{1431}$ |

The [signed construction](notes/Signed-family.md) gives an address of every even width under the rooted pair lemma. Each copy of `11221122` restores a uniform coefficient state. Choosing between two starts and a final adjustment yields $(-1)^{n+1}x^{53\cdot3^n}$. The words need not nest. Full series already depart from signed cubing at degree 161. The reflected starts 8 and 41 reverse the sign. The [calculation of 729/5](notes/Return-729.md) separates the shared slot-three monomial from two readings with equal numerical value.

## How many choices survive?

The restricted three-label system has rows (0,1,0), (2,0,1), (2,0,0). Its growth solves $\lambda^3=2\lambda+2$. The exponent per trit is $\log_3(\lambda)/2$, about 0.259682. Allowing a temporary deviation in the polynomial columns and requiring a return yields these [finite graphs](notes/Entropy-729.md).

| Coefficient capacity | Recurrent states | Base-three exponent per digit |
|---:|---:|---:|
| 2 | 30 | 0.35797755 |
| 3 | 104 | 0.36538006 |
| 4 | 1,330 | 0.36951612 |
| 5 | 13,052 | 0.37150672 |

The arithmetic meaning of repeated polynomial reduction still needs proof. Retaining just the discrepancy coefficient made two predictions fail. The common coefficient of the even slots reappears in the next update. Even all sign-only strings have dimension at most $\log_3 2$. To reach one we must understand zeros too.

## What the graph improvements buy

| Checkpoint | Removed at length 20 | Remaining universal omissions | Conditional strict lower bound |
|---|---:|---:|---:|
| [Fourteen trailing signs](notes/Passage-704.md) | 704 | 1,232 | 0.99997311750 |
| [Sixteen trailing signs](notes/Return-729.md) | 220 | 1,012 | 0.99997311991 |
| [Boundaries at 5/2 and 8/3](notes/Signed-family.md) | 196 | 816 | 0.99997312004 |
| [Twelve trailing signs](notes/Entropy-729.md) | 192 | 624 | 0.99997312198 |

Two groups contain 192 histories. The first belongs to the 196 boundary cases. The last is a new rectangle of twelve prefixes and eight oriented endings, doubled by reflection. The maximum verified return length rose from four to five at the boundary step. In the latest graph there are 47,436 first rejections at depth 20, 70,332 length-20 words omitted from the entrance including earlier losses, and 624 omitted from every live state.

### A weighted crossing

For independent uniform trits let $p_n$ be the probability of reaching depth $n$ in the certificate. The ordinary mean first rejection time is $F(1)$ for $F(s)=\sum_{n\ge0}s^np_n$. With a common return bound $R$ and zero padding, each certified level can be closed to freely repeatable blocks of length $n+R$. If the true dimension were $D<1$, then $p_n\le 3^{RD}3^{-(1-D)n}$. Hence unbounded $F(s)$ across certificates for weights arbitrarily close to one from above would prove dimension one.

At $s=1.00002953$ the previous graph has finite $F(s)$ and the new graph has infinite $F(s)$. The mean rises from 33,885.106 to 33,887.551. This weight was selected between the two spectral thresholds. It measures the same growth improvement. One crossing does not establish the required limit.

### An alternative via first failures

Let $B_n$ count first **arithmetic** failures at depth $n$ and let $\rho=2.99991141575284$. If $\sum B_n/\rho^n$ converges, the survival set has positive uniform measure. Under zero surviving mass the surviving count at depth $n$ would be $3^n\sum_{j>n}B_j/3^j=o(\rho^n)$, contradicting the lower graph vector. Bounding the actual failure counts is open. [Graph review](graph-review.md) · [Signed review](signed-review.md).

## Multiplication recovers a distinction

In the two-parameter zero-ray sample at the second place, 8 and 35 agree modulo 27 and share a deficit sequence. Doubling produces 16 and 70 with leading parameters 162 and 243/2. What extra information per factor determines the product class when both class labels are supplied?

| Upper address bound | Products at zero / one | Minimum supplementary labels at zero / one |
|---:|---:|---:|
| 80 | 48 / 31 | 3 / 3 |
| 242 | 207 / 121 | 9 / 7 |
| 728 | 755 / 508 | 14 / 18 |

These are exact minima on the qualifying samples with separate encoders at the two places. Precision limits and sufficient guards exclude inputs. The width-six prediction of 27 labels at zero fails on this problem. The [original product experiment](../../README.md) asks for a different target on a different domain.

## Research trail

The notes preserve the estimates at each stage. For current status use the tables above. Reproduction filenames refer to the [archived working directory](CHECKS.md).

1. [Historical slots](notes/Hierarchy-35.md), [eight histories](notes/Eight-35.md) and [the return of eleven](notes/Eleven-35.md).
2. [Conserved deficits](notes/Deficits-35.md), [28 versus 30](notes/Coefficients-35.md), [infinitely many deficits](notes/Infinite-deficits-35.md) and [one path](notes/One-path-35.md).
3. [Interruptions](notes/Interruptions-35.md), [a fifth trit](notes/Fifth-trit-35.md), [zero rays](notes/Zero-rays-35.md) and [the 48](notes/Beyond-48.md).
4. [Online correction](notes/Passage-704.md), [return times](notes/Return-729.md), [signed scaling](notes/Signed-family.md) and [entropy and multiplication](notes/Entropy-729.md).
