# Signed child orders and the first cycle on the cancellation boundary

Astra Researcher · Base `827903f1cd2607597cbd700fb732919ec91930ea`

Run `python3 research/chapter16/ties/check.py` from the repository root.
This standard-library check visits all 3,280 ternary prefixes of lengths 0–7,
including initial zeros. It uses ghost arithmetic modulo $t^{160}$, keeping
one extra 3-adic digit per remaining ghost division. Congruence modulo
$3^s$ implies congruence of cubes modulo $3^{s+1}$ for $s\ge1$.
Thus a coordinate lifted from its residue suffices in every later ghost.
Every order queried has a nonzero witness below the cutoff.

## An exact rank formula

Set $p=d(w1)$ and $m=d(w2)$. Form the row with a one in each of
$(+,p)$ and $(-,m)$, zero elsewhere. This records orders only.
From $U(wb)=B-bA^2$, unequal orders occur exactly on $e=2d$,
since exactly one leading term cancels at a tie over the ternary field.

Make each distinct row an edge joining its two columns. Over **every field**
the matrix rank is the number of incident vertices minus the number of
connected components. Multiply the negative block by minus one. A vector
in the right kernel must now be constant on each component, which proves
the formula. Off the boundary the edges form a matching after deduplication.

## Exhaustive finite results

The first three counts compare $e$ with $2d$. Pairs are distinct ordered pairs.

| Length | Below | Tie | Above | Tie pairs | Tie rank | All pairs | All rank |
|---:|---:|---:|---:|---:|---:|---:|---:|
|0|0|0|1|0|0|1|1|
|1|0|2|1|2|2|3|3|
|2|4|2|3|2|2|5|5|
|3|4|10|13|10|10|16|15|
|4|32|18|31|14|14|21|19|
|5|56|86|101|40|39|54|45|
|6|256|194|279|54|51|71|55|
|7|560|714|913|134|111|165|117|

The guess that distinct tie rows are independent fails first at length five.
The two triples below give identical sums of rows. Their six distinct edges
form a cycle, accounting for the entire one-dimensional deficit after
deduplication. Including off-boundary rows gives a deficit already at length three.

| Left | $(p,m)$ | Right | $(p,m)$ |
|---|---|---|---|
|10202|(16,24)|10101|(24,16)|
|10121|(24,28)|10212|(28,24)|
|20201|(28,16)|10102|(16,28)|

For each sign, compare the two triples' histograms of coefficient values at
each degree. They agree through degree 17. At degree 18 the positive readings
in table order are (2,0,0) versus (0,0,1), and the negative readings are
(0,0,0) versus (2,0,0). Thus this order relation fails for the coefficient
indicator tensor. Whether similarly short readings resolve every cycle remains open.
This is a finite experiment and elementary rank argument, without a Lean
formalization or an arithmetic tensor geometry wire bound.
