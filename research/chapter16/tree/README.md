# 16.27 · A branch map and a binary family of failures

Base `ee735141dfa70ceaed268503de61fa23048390ff`.
[Replay and explorer build](../../../CHECKS.md#cycle-eight).
The [explorer template](template.html) takes the complete census through
13 and selected measurements at 14–15. Its target is the signed
reversal test at ties. It marks missing data beyond the measured tree.

## The two-step test

At each of the 210 exceptional pairs of length 13 name the fast digit a
and the other sign b. Read suffixes on the 122 side and negate them
on the other. Apply the [length-nine formulas](../families/README.md)
to each side using its own depth d and delayed order m. The
[protocol](protocol.md), code and digest were frozen at
`2d0daf4a71f670214159645384ee7da6f43199e5` before the full traversal.
Some endpoints were already known, including the six zero-sign returns
and earlier targeted paths. This measures extension of an existing rule.

| Suffix | Predicted delay if tied | Observed tied pairs | Forecast failures | Actual failures |
|---|---|---:|---:|---:|
| 0, a, b | — | 0 | 0 | 0 |
| 00, a0, b0, ba, bb | — | 0 | 0 | 0 |
| 0a | m+4d | 210 | 210 | 201 |
| 0b | 6d | 210 | 46 | 46 |
| aa | min(m+5d,8d) | 210 | 172 | 163 |
| ab | 7d | 210 | 46 | 54 |

Tie status matched on both sides in all 2,520 tests. The rule got
456 failures and 2,038 nonfailures right, with 18 false alarms and
eight misses. Among the 840 tied pairs, both sorted order pairs
matched in 794. Untied rows made no numeric prediction.
[Output](results.txt) lists exceptions with forecast sorted orders
and observed signed orders, then TP, FP, FN, TN, correct tie status,
actual tied pairs and full matches including untied calls. The “known”
group isolates the six returns in the protocol. Other rows are not
guaranteed novel.

The 18 false alerts come from nine parents, each on both 0a and aa.
For example at 1221111110211 the predicted 0a delays 6582 and 6567
both become 6318. No general repair is claimed for these cancellations.

## A binary subtree from the eight misses

All eight misses are ab. At each corresponding parent **both aa and
ab triple the delay on each side**. The known aa rule predicted the
failure but underestimated the gap. The ab rule missed it entirely.

Here is a sufficient condition using the [window notation](../transfer/README.md).
Let a be the fast sign at a tie, $E=B+aA^2$ the delayed response and
$m=\operatorname{ord}E$. Assume

$$
2d<m<7d/3,\qquad W_0\ge4d,\quad W_1\ge7d.
$$

Put $X=A(wa)=E+aA^2$ and $Y=B(wa)$. Ghost comparison gives
$C(w)=A^3+O(4d)$, so the unit formula gives $Y=A^3+O(4d)$.
Since $X,Y$ have orders $2d,3d$, the intermediate word is off tie.
Also $W_0(wa)\ge7d$, giving $C(wa)=X^3+O(7d)$.
For **either** next sign s, put $u=was$. Then

$$
A(u)=Y-sX^2=A^3+O(4d),\qquad
B(u)=X^3+O(7d)=aA^6+E^3+O(7d).
$$

Consequently $B(u)-aA(u)^2=E^3+O(7d)$ has order exactly $3m$.
The opposite child has order $6d$. The new fast sign is −a,
the depth is $3d$ and the same strict ratio bound persists. The
windows after two units satisfy

$$
W_0(u)\ge\min(3W_0,21d,18d)\ge12d,\qquad
W_1(u)\ge\min(3W_1,27d,42d)\ge21d.
$$

Thus the result iterates. For paired equal depths and opposite fast
signs, each round gives **two** extensions at which the signed gap
triples. These are repeat failures. No statement is made here about
the other seven continuations at later stages.

[Seed checks](binary.py) give eight roots with depth 972 and delays
2043 and 2055. The two groups of four start with 12221110110 and
12222110110. At length $13+2k$ these roots give at least
$8\cdot2^k$ distinct failing pairs at depth $972\cdot3^k$ with
gap $12\cdot3^k$. The roots have equal length and the two choices
differ in the second digit of each block, so there are no duplicates.
This is a research proof, pending Lean. The [32 predictions](binary17.txt)
were frozen in `3ebca3e2d167451375436c0b2bc7461c7f9b2096` after
analyzing length 15. Direct traversal confirmed all 32 at length 17,
including fast signs, depth 8748 and delayed orders 18387 and 18495.

## A different question · where do failures begin?

The [two 32-state models](../language/README.md) were fitted on first
failures through 13. We sampled the union of their length-15 alerts,
checking length 14 as well as earlier prefixes. [Results](tested.txt)
give 48 of 51 and 54 of 55 confirmed, respectively. The first model
alone selected two words, neither correct. The second alone selected
six, all correct. Among their 49 common alerts 48 were correct.
Both models include previously tested examples. We did not enumerate
unflagged length-15 words, so recall is unknown.
