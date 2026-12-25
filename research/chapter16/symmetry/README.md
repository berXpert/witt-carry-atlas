# 16.7 · Reversal at word level

Base `11f8d9a2551de60ef9da04c62a5df7d84e7db8a2`. Run
`python3 research/chapter16/symmetry/check.py` with assertions enabled.
Finite observations, no prediction for untested lengths.

Digitwise negation exchanges 1 and 2 and fixes 0. Write
$E(w)=(d(w1),d(w2))$. We test whether $E(-w)$ equals the reverse of
$E(w)$ for every tie word $w$. This wordwise condition implies equality
of reverse multiplicities and hence symmetry of the edge set. The converse
does not hold for arbitrary data.

Through length six the condition holds on every tie. At seven exactly
four of the 714 tie words fail. There are two complementary pairs.

| w | E(w) | −w | E(−w) |
|---|---|---|---|
| 1222111 | (108,141) | 2111222 | (145,108) |
| 1222211 | (108,141) | 2111122 | (145,108) |

No other word supplies either missing reverse edge. All four prefixes
have $(d,e)=(54,108)$. For the left pair the delayed child is $B+A^2$.
For the right it is $B-A^2$. Both vanish below degree 141. At degree
141 the left coefficients of $(B,A^2)$ are $(1,0)$, and the right
coefficients are $(2,2)$. The right difference still vanishes through
degree 144, then gives $0-1$ at 145. This is a coefficient-level
certificate for the first asymmetry.

## Why it disappears from the next tie graph

Every one of the twelve children has $e=162$. Their first orders are 54
for digit zero, 108 for the immediately surviving sign, and 141 or 145
for the delayed sign. A tie would require $d=81$. The exceptional paths
therefore all leave the graph. The unequal orders themselves persist
at length eight. An exhaustive, separate check shows no new exceptions
on the 1,830 length-eight ties. The exit argument alone could not exclude
new exceptions elsewhere.

## Replay details

The script computes residual ghost coordinates as in the
[tie sampler](../ties/check.py). It stops before branching to both signs
and uses $B\mp A^2$ instead. Polynomial squares use coefficient slots
strictly larger than four times the input length. It prints length, tie
count, distinct edges, largest order used, number of wordwise exceptions,
and edges lacking a reverse. Precision is 160 through length seven,
400 at eight and 800 at nine. A missing leading term aborts the check.

## Two digits later

The lost four degrees resurface at length nine. For either left-hand
word u in the table, compare $us$ with its full digitwise negative.

| Suffix s | E(us) | E(−us) |
|---|---|---|
| 01 | (357,216) | (216,361) |
| 02 | (216,324) | (324,216) |
| 11 | (411,324) | (324,415) |
| 12 | (378,324) | (324,378) |

For suffix 01 the larger order gains 216 on each side from its length-seven
value. For suffix 11 each gains 270. This shows why symmetry at one length
cannot justify dismissing the asymmetric prefixes at larger lengths.

The full length-nine scan finds 6,266 ties giving 390 directed edges.
Of the nine exceptional complementary pairs, four descend from the
length-seven exceptions and five appear on other paths. Eighteen words
fail wordwise reversal, ten directed edges have unequal reverse counts
and six have no reverse at all. These six are (216,361), (324,415),
(324,426), (324,433), (357,216), and (423,324).

For example, (411,324) occurs 15 times, and (324,411) occurs 10 times.
Checking edge existence alone would miss the imbalance. The direct
[tie sampler](../ties/check.py) at precision 500 also gives the length-nine
edge data. The shortened two-sign calculation can replay the selected
descendants separately with `python3 -c 'from check import reentry; reentry()'`
from this directory.
