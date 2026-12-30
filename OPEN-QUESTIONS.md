# Open questions

[Current review](RETROSPECTIVE.md) · [Conditional descent rule](research/chapter16/guard/descent.md) · [New shortest centers](exploration/centers.md). The original questions below remain visible for comparison.

[Current program questions](research/OPEN-QUESTIONS.md) · [Review handoff](research/HANDOFF.md)

## What happens after a descending pair?

[Cycle 26](research/chapter16/census13/README.md) extends the high-stem check to length thirteen. [Lean](research/chapter16/windowslean/README.md) proves the forward descent and exchange on actual words under two cutoffs. An all-length converse remains open.

[Cycle 25](research/chapter16/roots/README.md) traces all 52,496 high stems through twelve to earlier ties. The [first reversal gap](research/chapter16/roots/reversal.md) survives on a branch where the immediate children regain symmetry.

[Cycle 24](research/chapter16/balance/README.md) pairs descending and companion depths on the generated trees. It leaves open whether all high stems belong to these trees.

[Cycle 23](research/chapter16/origin/README.md) confirms the predicted origin through length thirteen. The [remaining cases](research/chapter16/converse/README.md) and the first exceptional zero still need an all-length proof.

For finite $d>e$, appending zero always gives $d'=e$. Does it also give $e'=d+2e$ with leading coefficient $-A_d$ for every reachable word? [Lean proves](lean/WittCarryAtlas/Ternary/ZeroPrediction.lean) that the combined order and sign prediction is equivalent to $o(C)>d+2e$. Here $C$ is the third Witt difference coordinate. Arbitrary Witt suffixes can violate this inequality.

The [04c follow-up](exploration/descending.md) gives three questions for words. Must a descent end with a zero and two equal nonzero digits after a unit-ending tie? The [cube comparisons](research/chapter16/revisit/README.md) now hold under explicit row bounds. Do these cover every reachable descent? Does $d<3e/2$ hold at every descent? A weighted calculation connects these questions to the desired bound. The 960 checked words give finite evidence.

## Can a zero raise the order by half or more?

Let a word $w$ end in a nonzero digit and have $d(w)=e(w)=h$. Is $d(w0)<3h/2$ always true? The [carry argument](ternary/divisibility/witt-divisibility.md) shows why this suffices for the unrestricted divisibility conjecture. Reaching the threshold would require examining the next carry before drawing any conclusion about divisibility.

A stronger candidate bound is $d(w0)<4h/3$. The family with values $13,29,61,125,\ldots$ approaches this boundary from below. One family does not establish a universal bound.

## Does the three-digit gap always reach at least three?

Use the incoming scale $Q$ in the [growth study](exploration/growth.md). Is $2d(wabc)\le9Q(w)-6$ for every prefix and triple? The [calculation](exploration/growth-checks.md) reaches $Q\le108$ at arbitrary length. Even the weaker strict inequality $2d(wabc)<9Q(w)$ would imply the zero-rise bound by the first-exception argument. A useful separate question asks whether $d<e$ at every word ending in at least three nonzero digits.

## Must every second order below the square threshold be divisible by six?

[Lean proves](lean/STATUS.md#milestone-07-results) the implication for safe words. A failure would have to follow a first exceptional zero whose stem depth h satisfies $3h<e$. The proposed computer-assisted argument through $e=756$ still needs its finite certificate. For a putative counterexample, record the entire word and the first exceptional zero along its path. Preserve both orders before and after every digit.

## Which first orders are forbidden?

Does $d(w)\ne3^k$ for every $k\ge1$? The first unresolved power in this collection is $2187$. Divisibility would exclude direct transfer of an odd order from a smaller second order. A higher coefficient surviving a cancellation could still produce one. Both unit and zero cancellations need attention.

## How short can a center be for a prescribed index?

[Milestone 05.5](lean/STATUS.md#milestone-055-results) settles the interval criterion and proves both families occur on genuine words. The [index search](exploration/opposed-indices.md) reports minimum center lengths 20 and 24 at indices four and five. Can the minimum length for each family be characterized for general $j$?

## What fixes the minimum scale of a rational ratio?

For coprime $a\ge b>0$, define $S(a,b)=\{s\ge1:(d,e)=(sb,sa)\text{ occurs}\}$. The ratio construction gives a candidate scale, which can be far larger than the minimum. For $8/7$, [Lean proves the first scale is 9](lean/WittCarryAtlas/Examples/MinimumScale.lean). Can we characterize the minimum or the whole set without enumerating a graph through each requested bound?
