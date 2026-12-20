# Open questions

## What happens after a descending pair?

For finite $d>e$, appending zero always gives $d'=e$. Does it also give $e'=d+2e$ with leading coefficient $-A_d$ for every reachable word? [Lean proves](lean/WittCarryAtlas/Ternary/ZeroPrediction.lean) that the combined order and sign prediction is equivalent to $o(C)>d+2e$. Here $C$ is the third Witt difference coordinate. Arbitrary Witt suffixes can violate this inequality.

The [04c follow-up](exploration/descending.md) gives three questions for words. Must a descent end with a zero and two equal nonzero digits after a unit-ending tie? Do the input coordinates satisfy the two cube comparisons in that note? Does $d<3e/2$ hold at every descent? A weighted calculation connects these questions to the desired bound. The 960 checked words give finite evidence.

## Can a zero raise the order by half or more?

Let a word $w$ end in a nonzero digit and have $d(w)=e(w)=h$. Is $d(w0)<3h/2$ always true? The [carry argument](ternary/divisibility/witt-divisibility.md) shows why this suffices for the unrestricted divisibility conjecture. Reaching the threshold would require examining the next carry before drawing any conclusion about divisibility.

A stronger candidate bound is $d(w0)<4h/3$. The family with values $13,29,61,125,\ldots$ approaches this boundary from below. One family does not establish a universal bound.

## Does the three-digit gap always reach at least three?

Use the incoming scale $Q$ in the [growth study](exploration/growth.md). Is $2d(wabc)\le9Q(w)-6$ for every prefix and triple? The [calculation](exploration/growth-checks.md) reaches $Q\le108$ at arbitrary length. Even the weaker strict inequality $2d(wabc)<9Q(w)$ would imply the zero-rise bound by the first-exception argument. A useful separate question asks whether $d<e$ at every word ending in at least three nonzero digits.

## Must every second order below the square threshold be divisible by six?

The current argument covers $e\le756$ with no length restriction. For a putative counterexample, record the entire word and the first exceptional zero along its path. Preserve both orders before and after every digit.

## Which first orders are forbidden?

Does $d(w)\ne3^k$ for every $k\ge1$? The first unresolved power in this collection is $2187$. Divisibility would exclude direct transfer of an odd order from a smaller second order. A higher coefficient surviving a cancellation could still produce one. Both unit and zero cancellations need attention.

## Does the opposed recurrence give every first order in the narrow interval?

[Milestone 05.4](lean/STATUS.md#milestone-054-results) proves necessity of opposing contributions. Does adding a cancelled middle run of length at least four give the converse? The [word calculation](exploration/opposed.md) predicts $d/W=37/32-1/(16 f 3^j)$ inside the open interval $(9/8,7/6)$. The [index construction](exploration/opposed-indices.md) gives a paper proof of both choices of $f$ at every positive index in the polynomial recurrence. The comparison with the first surviving Witt coefficient awaits verification.

## What fixes the minimum scale of a rational ratio?

For coprime $a\ge b>0$, define $S(a,b)=\{s\ge1:(d,e)=(sb,sa)\text{ occurs}\}$. The ratio construction gives a candidate scale, which can be far larger than the minimum. For $8/7$, the first scale is 9. Can we characterize the minimum or the whole set without enumerating a graph through each requested bound?
