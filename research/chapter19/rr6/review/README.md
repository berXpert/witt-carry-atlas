# RR6 review · Two sharp ways to read the head

Base `7c54849437631ae937d08a05cfa9f68826ae0ff6` ·
[Forecast](../forecast.md) `3ed08ab` · [Replay](check.py) · [Witnesses](expected.txt)

For the **56 silent fifteen-unit histories** of [RR5](../../rr5/ghost/README.md),
write $U=A(f), V=B(f)$ with a common unknown order-one substitution
$f$ over $\mathbf F_3$. A jet through offset $(a,b)$ includes U through
$6561+a$ and V through $10935+b$. In the forecast window $a,b\le162$,
the sharp criterion to recover depth on **each** of the four mixed
fibers is
$$
(a\ge27\ \text{and}\ b\ge27)\quad\text{or}\quad b\ge57.
$$
The same criterion recovers the leading coefficient in the observed
parameter, even as a separate target. The second option needs no U at
all. Both work across the 56 words without supplied labels. This
concerns jet precision. Counting individual coefficient queries or
designed linear measurements is a separate question.

## Branches and the two decoders

Let $h$ and L be depth and leading coefficient of
$H=g^7+g^5E+E^3$ with $g=s(A+B)$ and $E=sB-A^2$. Since
$\delta=\operatorname{lc}(f)$ is a unit, the observed head is
$(h,\delta^hL)$. Only 32805 is odd among these depths. Reversal changes
its scalar, so an orientation is needed to transport that scalar back
to the original parameter.

With silence promised, read $s=V_{8748}$. When $V_{10908}=0$, output
$(32814,1)$ if $V_{10206}\ne0$, and $(32808,1)$ otherwise. The remaining
44 histories lie on the four mixed fibers. There $x=-V_{10206}$.

On a mixed fiber, if $V_{10935}\ne0$, output $(32805,-xV_{10935})$.
Otherwise use either rule.

* **Joint jets.** Put $D=V_{10962}-sxU_{6588}$. Output $(32856,-xs)$
  if D vanishes and $(32832,xD)$ otherwise.
* **V alone.** Put $q=V_{10986}$ and $K=V_{10992}-s q V_{10962}$.
  Output $(32856,-xs)$ if K vanishes and $(32832,-xsqK)$ otherwise.

The formulas are finite comparisons with raw graph heads. The following
argument explains why changing parameter preserves the readings they use.

## Parameter calculation

Write $f=\delta t(1+\alpha t+\beta t^2+\gamma t^3+\cdots)$.
A term of degree i moves by multiples of the largest power of three
dividing i. Negative-offset sparse slots are even and fixed by this
rule, since each can move only to offset zero or later.

On a mixed fiber the negative offsets in B are
$-2187,-729,-81,-27$ with coefficients $s,-x,x,s$ respectively.
At offset zero their contributions sum to
$\alpha(4s-14x+134x+404s)=0$ in the field. Thus
$V_{10935}=\delta B_{10935}$, and $B_{10935}$ is 1 or 0 by the census.

On the zero branch the only possible nonnegative slots in B through
offset 57 are $27,51,54,57$, and in A through 27 only 27.
Write $T=2\beta+\alpha^2$. At offset 27 only the term at offset
$-27$ can shift into the reading. The exponents divided by 27 are
242 for A and 404 for B, both 2 modulo three. Consequently
$$
U_{6588}=A_{6588}+xT,\qquad V_{10962}=B_{10962}+sT.
$$
Offset 51 is fixed. At 57 only 51 can enter, since 54 has increment
divisible by nine and the earlier exponents are divisible by 27.
Here $10986/3=3662$ is again 2 modulo three. Thus
$V_{10992}=B_{10992}+qT$. All these readout degrees are even.
Both D and K cancel the shifts.

## Sharpness by literal equality of truncated series

Within each row below transform the first history by
$f_1=t(1+2t^6+t^7)$ or $f_2=t(1+t^2+t^3)$ and keep the corresponding
other history in its word parameter. The table lists equalities of
both complete jets at the indicated inclusive offsets.

| xs as two signs | input at 32856 | matches after $f_1$ at (162,26) | matches after $f_2$ at (26,56) |
|---|---|---|---|
| 11 | `212112121111122` | `212111212222122` | `212122121111122` |
| 12 | `212112121111111` | `212111212222111` | `212122121111111` |
| 21 | `121221212222122` | `121222121111122` | `121211212222122` |
| 22 | `121221212222111` | `121222121111111` | `121211212222111` |

Every matching history has depth 32832 and the opposite leading trit.
The substitutions are tangent, so orientation information cannot
remove these collisions. Every cut excluded by the criterion is
coordinatewise below at least one of the two listed cuts. No conclusion
about extending A beyond offset 162 is required.

## Reproduction

From this directory with Python 3, C++17, pkg-config and GMP run

~~~sh
tmp=$(mktemp -d)
c++ -O3 -std=c++17 ../../../../exploration/fast_suffix.cpp $(pkg-config --cflags --libs gmp) -o "$tmp/ghost"
python3 -B check.py "$tmp/ghost" | diff -u expected.txt -
~~~

The replay selects the silent set by [sparse recurrence](../../../chapter18/support/README.md),
checks agreement with the RR5 tie table and obtains fresh integer jets
on these 56 inputs only. The comparison uses the same ghost engine as
RR5. It independently multiplies the graph series through 32856.
Omitted A terms start at 6724, so their effect on $g^7$ starts at
32968. Omitted E terms start no earlier than 10993, affecting $g^5E$
from 32863 and $E^3$ from 32979. Changes through the g factor of
$g^5E$ start later still.

Both orientations and all 27 choices of the first three principal-unit
coefficients are tested on every input. The formulas above justify
ignoring higher coefficients for the readings actually used. The
collision test instead substitutes each full indicated polynomial,
including its degree-seven unit term for $f_1$. This is a finite
research result, conditional on the silent set and ghost arithmetic.
