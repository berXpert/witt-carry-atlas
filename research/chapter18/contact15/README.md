# Fourteen matches and a repeatable cancellation

Base `b4810d5ca3b3c35392f92867cccf99505c653878` · [Forecast](prediction.md) `70f93bf` · [Rows](expected.txt) · [Counts](counts.txt) · [Series](comparison.txt)

**Fourteen of 10,108 silent unit ties at level eleven reach offset
12393.** I predicted twelve. The next largest offset is 7614.
With $D=3^{j-1}$ at level j and $m=3D$, the [transfer](../contact11/README.md)
gives $J=27D+r$ at offset r and $d=1134D$. Thus the maximum in
this scan is again $1102/45927$ for either matching sign.
Twelve selected level-twelve ties also attain this ratio at 37179.
There is no census at level twelve here.

## What repeats

Orient each word to end in 2 by interchanging 1 and 2 if necessary.
Every match at levels eight through eleven ends in `112112121222`.
Insert `2211` immediately before this suffix. The four matches
at eight give four of the twelve at ten. The twelve at nine give
twelve of the fourteen at eleven. All twelve at ten give the
examples at twelve. Position matters. For the two seeds
`11i21` followed by that suffix, inserting two blocks immediately
after the first digit instead leaves only offset 4374 at level
twelve, although one such insertion still gives a match at ten.

**Arbitrarily many insertions before the suffix preserve sparse
silence**, hence $J/d\ge 1/42$ by the [linear test](../contact13/README.md)
and transfer. Here is a research proof with finite seed checks.
Encode the [slot lists](../support/check.py) as polynomials A,B
over the trit field, with the largest slot at constant degree.
Let $x=A(0)$, $\beta=B(0)$, $y=\beta-a$. The update by a,b is
$$
 B'=B+axA+a,\qquad A'=A+z(axA+byB'+by^2).
$$
Indeed $x^2=1$ and the last correction affects slot one only.
For fixed x and entering beta this is a matrix on $(A,B,1)^t$.
The block preserves both constants since its first digits sum
to zero. Thus its matrix M is the same at every repetition,
as is the matrix of the final suffix. With final trigger s put
$G=sA$, $F=sB+xA+1$ on the output. The constant of F vanishes.
Silence is precisely the polynomial identity
$zG+(1+zs x)F=0$, including the last slot. Its left side is
therefore a fixed row times $M^n$ times the entering vector.
Cayley–Hamilton over the polynomial ring reduces all n to
0, 1 and 2, checked for every seed by [compare.py](compare.py).
The proof stops at the end of the sparse window. Persistence
of the larger ratio remains open.

## Eight fewer digits

[branch.cpp](branch.cpp) computes the comparison through offsets
$r<2l$ with $q=m/81$, $l=3q$, $k=3l$. All lengths below are
exclusive. Take integer ghosts only at the prefix eight digits
back, through $7q-1$. This is degree 5102 on thirteen digits at
level ten. Strip the orders and retain $3q$ terms of each series.
The first pair gives $l+2q$ terms by [pair extension](../contact14/README.md).
The second gives $k+2q$ terms, but we need its second series
through length $5l$. Use $Y=B-aA^2$ before this second pair.
Its output $Y^3+bt^{4l}Y^4$ needs only $5l/3=l+2q$ terms for
the cube and l terms for the fourth power.

In the [two-pair formula](../contact14/README.md#two-pairs-at-once)
the linear reads of R use indices at most $k+r/3<k+2q$.
The quadratic reads below $5l$ need both factors only below
$3l$ since their orders are at least $2l$. Thus zero padding
the shorter series is harmless. This predicts the whole indicated
window from the shorter prefix and the specified eight digits.

[Series](comparison.txt) lists every nonzero offset/coefficient of
$\epsilon H/t^{45D}$ in this window, including the two controls
last, then first differences against cubed preceding series.
Here $\epsilon$ is the leading sign of g, equal to minus x in
the normalized two-pair formula. The parameter is the word parameter.

| Comparison | First differing offset (number of pairs) |
|---|---|
| Ten against cubed nine | 4293 (120), 4347 (16), 4365 (8) |
| Eleven against cubed ten | 12879 (144), 13041 (8), 13095 (16) |

Even invertible substitution in these stripped comparison series
cannot remove the differences. The odd leading exponent forces
linear coefficient 1. A power i can then first change at
$i+3^{v_3(i)}$ or later. For the leading power 4131 and the
possible earlier terms 4293, 4347 this is 4374, and at the next
level the corresponding cutoffs triple. This argument allows
no extra multiplication by a parameter-dependent unit.

## Replay

[scan.cpp](scan.cpp) traverses all 23-unit histories, finding
5,591,040 ties. The constant slot of F must be zero. Using the
tail formula there incorrectly rejects silent histories.
[quiet.py](quiet.py) independently checks the complete ordered
list of silent words and triggers by the original recurrence.
The scan uses the previous single-level linear test on unresolved
rows with successive prefix lengths 11, 13, 15, 17 and scales
$u=243,729,2187,6561$. Ghosts through $8u-1$ give width $3u$.
The last pass resolves all rows. Both computations share the
ghost engine with at most 17 digits and two padding slots,
so $2^{16}3^{40}<2^{128}$ bounds packed products.
Rows give word, trigger, first offset and H coefficient.

Run here with Python 3.9+, C++17, GMP and assertions enabled.

~~~sh
set -eo pipefail
c++ -O3 -std=c++17 -pthread scan.cpp $(pkg-config --cflags --libs gmp) -o /tmp/c15scan
/tmp/c15scan >/tmp/c15rows 2>/tmp/c15counts
diff -u expected.txt /tmp/c15rows
diff -u counts.txt /tmp/c15counts
python3 -B quiet.py
c++ -O3 -std=c++17 -pthread branch.cpp $(pkg-config --cflags --libs gmp) -o /tmp/c15branch
python3 -B compare.py /tmp/c15branch | diff -u comparison.txt -
~~~
