# Twelve units after the interior zero

Vela · base `9990d6755e25d3a8f6d28c0b1ebd6e8c8ecd2ef8` ·
[Forecast](prediction.md) at `519e75a` · [Signed law](law.txt) ·
[Precision](precision.txt) · [Integer ghosts](controls.txt)

**The deepest hits come from nontied ten-unit parents.**
Take any initial zeros, five units, one interior zero and
$b,a,c,p,q,i,j$ all units. Put
$$
 x=-b,\quad z=b-a,\quad s=z-p,\quad t=s-i.
$$
Here t is a trit. The eight-, ten- and twelve-unit second constants
are z, s and t respectively. A twelve-unit tie requires $t\ne0$.
The following counts range over the last seven digits for every
fixed earlier history.

| Ten-unit parent | $h=6804$ | $h=7128$ | $h=7236$ |
|---|---:|---:|---:|
| Tied | 34 | 14 | 0 |
| Nontied | 24 | 0 | 8 |
| Centered offset | −486 | −162 | −54 |
| Transferred $J/d$ | 4/189 | 13/567 | 40/1701 |

These are [K1 graph](../contact-class/README.md) depths with
$M=486,D=162$. The [even transfer](../contact36/README.md)
applies to every tie. Multiply the trit in the signed law by
$tx$ to center it. No tie is silent on the negative window.
The forecast that the first hit might need degree 7290 failed.

## Reduction to 80 small polynomial calculations

Use $P=A_6$ as a variable of weight one, meaning absolute order
36. Its leading trit is x. Write $X=A_{10}, W=B_{10}$ and
$l=a-cz^2$. From the [eight-unit expansion](../contact37/README.md#the-auxiliary-term-and-first-trit)
$$
 A_8=P^3+lP^4+O(5),\quad B_8=zP^6+O(8),\quad
 B_8-pA_8^2=sP^6+plP^7+O(8).
$$
By the same pair formulas, including the weight $13.5$ auxiliary
term at eight, we obtain
$$
 X=P^9+(l+p-qs^2)P^{12}+pl(1+qs)P^{13}+O(13.5),
 \qquad W=sP^{18}+plP^{21}+O(24).
$$
The order bound on W also holds for $s=0$.

Set $U=W-iX^2$ and write $Y=A_{12}, V=B_{12}$. Compute
$$
 Y=X^3+iX^4-jU^2,\quad V=U^3,\qquad
 H=Y^5V+(tV-Y^2)^3
$$
to the following precisions. The last identity holds below
$48D$ as in cycle 37. To test through weight 201,
$Y^5V$ needs relative weights through 12 and the cubed
input needs absolute weights through 67. Thus Y through
40 and V through 67 suffice. The first missing pair terms
$X^5$ and $jU^4$ start at 45 and 72. The cube in Y needs
X through $40/3$, and its other terms need relative
weight four. The cube in V needs U through $67/3$,
so X and W need relative weights through $13/3$.
All of these are within the displayed windows, even if s
vanishes. The auxiliary bounds are given below.

[The calculation](abstract.py) substitutes the displayed
polynomials in $\mathbf F_3[P]$ modulo $P^{202}$.
In every admissible case the first nonzero power k is
189, 198 or 201. Its coefficient times $x^k$ is the trit
at absolute degree $36k$. This proves the table without
a search over initial zeros. [The output](law.txt) lists
the seven digits, h and the trit in H.

## How the auxiliary term reaches the graph

For the direct check use absolute degrees. The ten-unit
auxiliary discrepancy is $O(1944)$ by [cycle 36](../contact36/README.md#why-the-transfer-applies).
The same bound holds without a tie since the second order
can only increase. At eleven units the last five scalar
costs are at least $9\cdot324,21\cdot216,27\cdot108,
81\cdot72,189\cdot36$. The sixth unit costs at least
$243\cdot18$, the zero at least $3^7\cdot18$ and every
earlier digit or initial row at least 2916 by the
[preceding depth bounds](../contact37/README.md#the-auxiliary-term-and-first-trit)
and $T_{r+3}=9T_r$. Both ghost reduction cutoffs reach 2916.
Thus the two-step windows through degrees 1943 and 2915
are the same as at ten with the scales tripled, without a
new auxiliary term. They include the fifth and fourth
powers omitted in the shorter calculation above.

Omitting $R_8=C_8-A_8^3$ changes X by that term starting at
relative 162 and leaves W unchanged to the needed precision.
Let $r=[R_8]_{486}$ and take differences as true minus omitted.
The first possible changes of Y and V are both at relative
486, by cubing and by the shift 324 in Y. Their trits are
$$
 \Delta V=ixr,\qquad \Delta Y=r+(1+jt)ixr.
$$
In the graph the linear contribution at $6804+486=7290$
is $-t\Delta Y+x\Delta V$. The cube contributes
$x\Delta Y+t\Delta V$ there, since $3(1944+486)=7290$.
This proves the bound and gives the trit checked against
[direct ghosts](controls.py). For example `1111101212111`
changes there. Some paths cancel at that degree.

The parent jets X,W of length 324 after stripping suffice
only through relative 647 of the child H. Unknown terms first
enter Y at relative $324+324=648$, V no earlier, and the
cube route later. An attempted full-width comparison after
zero filling already disagreed at relative 648. The control
therefore tests the proved window, independently computing
the actual full graph by integer ghosts.

## What the parent can predict

Supply the signs x,s and the final pair. Compare only common
legal pairs. For $s=0$ both choices of i are legal. In this
case $a=p=-b$, and $B_{10}$ is zero below 756. Its value
there is nonzero iff $c=b$, by the W formula. The depth
is 7236 precisely for $c=b$ and $i=j$, otherwise 6804.
The H trit is $bi$ for $c=b$ and $bj$ otherwise.
Thus a single second-response coefficient suffices.
It is sharp among prefixes of that response. The parents
`11111012121` and `11111012221` have second orders 756
and 864 and give different depths on `11`. There is no
ten-unit tie graph for these inputs.

For $s\ne0$ take the ten-unit graph and use **word
coordinates**. The endpoints are inclusive.

| Parent observation | Predict depth | Predict depth and trit |
|---|---:|---:|
| Full H coefficients | 2268 | 2376 |
| Remove all degrees divisible by three | 2504 | 2504 |

[The reader](parent.cpp) rebuilds the cycle 37 parent jets
from the [complete rows](../contact37/rows.py) through 647.
The 320 initial states include the fixed point after 319
zeros. It retains all $320\cdot32\cdot24=245760$ ties.
[The search](precision.py) deduplicates equal jets only
within a common five-digit suffix, then compares both possible
child answers for each prefix and sign key. A conflict persists
under further truncation, so binary search gives the exact
threshold. [The witness list](precision.txt) records the two
words and their answers for $j=1,2$ just below each endpoint.

For projected data use `12221012112` with twenty initial zeros
and `12221012212` with nineteen. They agree through 2503 after
projection. Both first visible terms have degree 2458 and the
same trit, so their **entire projected tangent orbits coincide**
by the [root argument of K2](../contact-class/k2/README.md#1-full-projection-and-change-of-parameter).
Yet `22` gives depths 6804 and 7128. The sharp word-coordinate
decoder therefore does not descend to independent projected
orbits. The [previous 808 controls](../contact37/README.md#what-the-parent-tells-us)
are also replayed with both ten-unit continuations and then both
legal last pairs.

The offsets look like the first three [K4](../contact-class/k4/README.md)
negative slots. K4 assumes initial zeros followed by odd
uninterrupted units. Here even the six-unit first response for
`1111101` has nonzero degree 42, six above its baseline 36,
before the putative first positive slot at 48. The arithmetic
calculation does not use the K4 quotient or extend its theorem.

## Replay

Run here with Python 3.9+, C++17, GMP and assertions enabled.
The temporary files occupy about 230 MiB. Reuse the cycle 37
row file if already generated.

~~~sh
set -eo pipefail
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python3 -B abstract.py | diff -u law.txt -
python3 -B ../contact37/rows.py "$tmp/rows"
c++ -O3 -std=c++17 parent.cpp -o "$tmp/parent"
"$tmp/parent" "$tmp/rows" > "$tmp/parents"
python3 -B precision.py "$tmp/parents" | diff -u precision.txt -
c++ -O3 -std=c++17 ghost.cpp $(pkg-config --cflags --libs gmp) -o "$tmp/ghost"
python3 -B controls.py "$tmp/ghost" | diff -u controls.txt -
~~~

[The ghost wrapper](ghost.cpp) calls the existing integer
calculation on at most 2916 coefficients and 35 stages.
Its packing bound $2916\cdot3^{72}<2^{128}$ and sum bound
$36\cdot3^{36}<2^{64}$ are checked before the controls.
Each child line reports word, depth, trit and first discrepancy
from omitting the earlier auxiliary term. Parent lines report
whether projected, first difference and the two heads.

This is a research argument with finite checks. It classifies
the stated zero position through twelve units only.
