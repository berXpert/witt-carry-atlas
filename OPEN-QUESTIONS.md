# Open questions

## Can a zero raise the order by half or more?

Let a word $w$ end in a nonzero digit and have $d(w)=e(w)=h$. Is $d(w0)<3h/2$ always true? The [carry argument](ternary/divisibility/witt-divisibility.md) shows why this suffices for the unrestricted divisibility conjecture. Reaching the threshold would require examining the next carry before drawing any conclusion about divisibility.

A stronger candidate bound is $d(w0)<4h/3$. The family with values $13,29,61,125,\ldots$ approaches this boundary from below. One family does not establish a universal bound.

## Must every second order below the square threshold be divisible by six?

The current argument covers $e\le756$ with no length restriction. For a putative counterexample, record the entire word and the first exceptional zero along its path. Preserve both orders before and after every digit.

## Which first orders are forbidden?

Does $d(w)\ne3^k$ for every $k\ge1$? The first unresolved power in this collection is $2187$. Divisibility would exclude direct transfer of an odd order from a smaller second order. A higher coefficient surviving a cancellation could still produce one. Both unit and zero cancellations need attention.

## What fixes the minimum scale of a rational ratio?

For coprime $a\ge b>0$, define $S(a,b)=\{s\ge1:(d,e)=(sb,sa)\text{ occurs}\}$. The ratio construction gives a candidate scale, which can be far larger than the minimum. For $8/7$, the first scale is 9. Can we characterize the minimum or the whole set without enumerating a graph through each requested bound?
