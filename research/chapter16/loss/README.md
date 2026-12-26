# Why cancellation can outlive identity

Base `70c90196bcab9ca19b97bb03bb2783074d078355`. One unknown ternary word, including leading
zeros. Observe the coefficients of its parent response A from degree
2 through K inclusive. Any decoder is allowed. The most instructive
eleven-digit collision is

| Word | Positive child | Negative child | Delay | Delayed sign |
|---|---:|---:|---:|---|
| 21111221122 | 1245 | 972 | 273 | + |
| 21111221211 | 972 | 1245 | 273 | − |

The words agree through degree 886. Even the amount of cancellation
agrees. The first degree separating them is 887. These are two of
the four words still ambiguous at 886. The other pair has exactly
the same exchange of orders.

## The arithmetic explanation

Write $d=\\operatorname{ord} A$, $e=\\operatorname{ord} B$. The
two child responses are $B-A^2$ and $B+A^2$. Unequal starting orders
give both children the same lower order. At $e=2d$, the leading
coefficient of the square is 1 over the ternary field. Exactly one
sign cancels. Thus the event needs just the equality of orders,
the side needs the leading sign of B at equality, and the size needs
the first surviving term. The parent coefficients do not directly
supply B. How soon they determine those features is a separate question.

For the two odd zero-free words above, the [proved run law](../sign/README.md)
gives $d=486$ and the coefficient of B at 972 is
$\\beta=w_1-\\sum_i w_{2i}$ modulo three. Their even positions
sum to 7 and 6 respectively. The residues are 1 and 2, both nonzero.
The cancellation flag sees $\\beta^2=1$ in both cases. The sign
sees the difference. This derivation uses the words to explain
the collision. It does not assume a decoder can see those digits.

There is a second mechanism. At ten digits the words 2111122122
and 2111122112 agree through 451. Both have $d=324,e=486$ and
child orders (486,486). Their late difference cannot affect either
leading order. The [delayed-child calculation](../survival/README.md)
explains every last word collision at lengths nine and ten via two
seven-digit seeds. For seed orders 54 and 145 the first separating
degree moves from 290 to 452 after one common sign, then to 870 after
two identical common signs. At length eleven a different obstruction
wins. The 870 construction is a lower bound.

## The full census

Define floor as the smaller child order, gap as the absolute difference,
and sign as the comparison including equality. The tie flag is gap
positive. Floor and gap give the unordered pair, and adding the sign
gives the ordered pair. The threshold for a tuple is the maximum of
the thresholds of its components, since a decoder can combine them
and a tuple decoder can project them.

| Length | Tie | Floor | Gap | Sign | Ordered pair | Word |
|---:|---:|---:|---:|---:|---:|---:|
| 6 | 34 | 41 | 34 | 34 | 41 | 49 |
| 7 | 83 | 82 | 93 | 93 | 93 | 93 |
| 8 | 104 | 117 | 104 | 114 | 117 | 147 |
| 9 | 253 | 241 | 279 | 279 | 279 | 290 |
| 10 | 328 | 361 | 328 | 342 | 361 | 452 |
| 11 | 757 | 742 | 837 | 887 | 887 | 887 |

The [frozen prediction](../forecast/README.md) missed all four
specified endpoints. Its 837 for sign and pair matches the gap and
unordered pair **in retrospect**. At even lengths 2 through 10 the
gap threshold equals the tie threshold. At odd lengths 3 through 11
the floor is available before the tie. These patterns are candidates
for testing, with no all-length conclusion.

| Eleven-digit K | Ambiguous groups | Words in them | Groups with mixed signs | Groups with mixed gaps |
|---:|---:|---:|---:|---:|
| 757 | 280 | 657 | 78 | 22 |
| 837 | 18 | 44 | 8 | 0 |
| 886 | 2 | 4 | 2 | 0 |
| 887 | 0 | 0 | 0 | 0 |

At 757 all 280 groups agree internally on the tie flag. In 130 of
them cancellation actually occurs. Thus ambiguity includes genuine
cancellations. A decoder refusing to guess a mixed label would abstain
on the corresponding groups. No word was discarded for insufficient
depth. The [Lean criterion](../fiber/README.md) explains why agreement
inside every group is both necessary and sufficient.

## Paying only for the missing information

Keep [2,757] and allow individual additional degrees **758 through
1023**. There are 539 indistinguishable word pairs, of which 247
disagree on the ordered label. The following minima apply to this
fixed starting observation and finite pool.

| Target | Minimum extras | One solution | Distinct transcripts |
|---|---:|---|---:|
| Unordered pair | 3 | 774, 810, 837 | 177,082 |
| Sign or ordered pair | 3 | 873, 975, 1003 | 177,141 |
| Word | 4 | 810, 843, 951, 956 | 177,147 |

Consequently the coincidence of the last three contiguous endpoints
conceals a strict separation for sparse additions. With [2,837]
already available, degrees 870 and 894 together recover every word.
These are single-word results. They do not imply linear decoding,
erasure protection or lower wire cost.

## Reproduction and limits

[Code](census.py) and [raw output](results.txt) use the prefix-free
[adaptive generator](../forecast/generate.py). Previously unique rows
need no further coefficients. All pairs surviving 757 have entries
through 1023. Within a sorted prefix group, any label change occurs
across some adjacent pair. The maximum first difference of such pairs
is the sharp endpoint. For sparse recovery, encode each degree by a
bit mask of separated pairs. Branch on a still uncovered pair, trying
all masks covering it in increasing budget searches. Equal masks are
interchangeable. [A second check](independent.py) exhausts smaller
subsets directly for ordered pair and words on the same inputs.
Target indices 1, 4, 5, 8 in the log denote sign, unordered pair,
ordered pair and identity. See [commands](../../../CHECKS.md#cycle-twenty-one).

The [regular hexagon control](polygon.md) addresses wire cost separately.
