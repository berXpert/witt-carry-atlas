# Why 122112211 stands alone

Base `5dff98dfd76a6e09a81ea6461b8e4491e98dbf0f`.
The [four prefix maps](../language/README.md) leave precisely one first
failure unpaired through 13. There are two complementary explanations.
A finite comparison shows that the two sides have **different** partners.
A boundary calculation explains how their delays split.

## One side at a time

Take the four readings d, e and both signed child orders. Every equality
in this table holds for all 121 suffixes of lengths zero to four, including
zeros, appended unchanged to both words. A minus means digitwise negation.

| Side | Other words with the same observed subtree |
|---|---|
| 122112211 | 111212111 and 112212111 |
| −122112211 | −111222211 and −112222211 |

At the root the sorted child orders are (324,411) and (324,407).
Exhausting all length-nine words, the only orientation pair having
this unordered pair of sorted pairs is the original one. Thus even
allowing independent interchanges of the child signs and exchanging
the two sides cannot supply a distinct joint partner at that length.

Going back two digits gives a useful control. Compare 1221122 to 1112121
or 1122121. Among 1,093 continuations through length 13 just one,
`201200`, differs. The readings are (486,2490,972,972) versus
(486,2484,972,972). Comparing −1221122 to −1112222 or −1122222 gives
no discrepancy through that cutoff. These are observed order equalities,
not polynomial identities or claims beyond the census.

There are nine orientation pairs at length seven with d=54 and sorted
child orders (108,135). Append two copies of the fast sign and do the
opposite on the negative word. Four pairs give delays (405,405), two
give (411,411), two give (407,407), and only 1221122 gives **(411,407)**.
Thus neither individual delay is exceptional by itself.

## The boundary of the negative fork

Research argument using the [unit fork expansion](../forks/README.md).
Retain its hypotheses on U, X, Y, R and the W windows with ε=−1,
but replace the strict lower bound on m by equality $m=15r/2$.
Write w for the exit, c for its fast sign, and normalize by multiplying
the responses by c, so that c becomes +1. In particular X and Y are
the normalized coordinates of the prefix before the exit. E is the
normalized delayed response at w, of order m. Let F be the response
of the delayed child after appending c twice to w, in the *old*
normalization. The new fast sign is −c because the opposite child has
order $18r$ whereas the expansion below has higher order.

Define $H=E^2+X^6Y$. Then

$$
F=E H+O(375r/16).
$$

Here the remainder has order at least the stated real bound. Indeed the
fork calculation for b=ε=−1 and q=−1 retains $X^6YZ+Z^3+X^8Z$
with $Z=E+O(9r)$. The substitution costs at least $24r$ and
$X^8Z$ starts at $47r/2$. The discarded monomials of nominal weight
at least 25 have actual order at least $25(15/16)r$ at equality,
which still exceeds $45r/2$. The coordinate transitions and the W
bounds in the fork argument only require the lower-order identities
for this calculation. The strict comparison between the first two
retained terms is precisely the step that must change.

At degree $15r$ the coefficient of H is $1+y$, where y is the leading
coefficient of Y. Indeed every nonzero ternary coefficient squares to
one, and X,Y have orders $2r,3r$. For y=−1 the next delay strictly
exceeds $45r/2$. For y=+1 it equals $45r/2$, so the boundary survives
once at scale $3r$. In this second case the recurrent coordinate
hypotheses follow as in the fork proof. The new Y has leading term
$Y^3$ in the old normalization since $P=Y+O(4r)$ and
$Y'=P^3+O(12r)$. Renormalizing to the new fast sign changes this
leading coefficient to −1. **The equality cannot survive two successive
fast doubles.** This comparison alone gives no upper bound once H
cancels deeply.

More precisely if $\operatorname{ord}H=15r+j$ with $0\le j<15r/16$,
the new delay equals $45r/2+j$. The two sides of the observed path give

| Exit w | r | m | y | j | New delay |
|---|---:|---:|---:|---:|---:|
|12211 and its negative|6|45|1|0|135|
|1221122|18|135|−1|6|411|
|2112211|18|135|−1|2|407|

So both leading terms cancel at the second transition. It is the
different **next** orders of H that explain the four-degree split.
The [finite certificate](results.txt) checks the needed windows and
polynomial hypotheses separately on each side and verifies the predicted
leading term by direct ghost computation.

At 122112211 and its negative, $r=54$ and both delays lie strictly
between 405 and 486. The windows are 972 and 2916 for the respective
W tests. The existing strict negative fork now applies indefinitely.
Append 22, then 11, alternating thereafter, and use opposite digits
on the other side. At step k the depth is $162\cdot3^k$ and the two
delays are $405\cdot3^k+6$ and $405\cdot3^k+2$. This follows by
adding $15r$ at each step and tripling r. These are repeat failures.

## Replay

Run with Python 3.10+ and assertions enabled. Omit the directory to
run only the polynomial certificates. The directory argument uses the
[ancestry census](../ancestry/README.md) files atlas7 through atlas13.

```sh
python3 research/chapter16/unpaired/check.py "$CENSUS"
```

The polynomial replay uses precision $24r$ exclusive. It verifies the
auxiliary-coordinate hypothesis via the zero continuation identity from
[amplification](../amplify/README.md). No Lean verification is claimed.
