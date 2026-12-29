# RR25 · Carry charts through offset 54

Base `8d26ee916bb5d3e211b3650a6390351fcd10997d`.
The [raw checker](check.py) evaluates the integer ghosts of all 56
[RR5 silent histories](../../rr5/ghost/README.md) through degrees
6615 and 10989. It verifies the [RR24 hypotheses](../../rr24/carry/README.md)
again and adds nine offsets. The checks assume the RR5 selection and
ghost computation and use no transformed point census.

Use offsets from 6561 and 10935. Write $A_j,B_j$ for raw coefficients
and $U_j,V_j$ for coefficients after the common change
$f=etF(t)$ with $e=\pm1$ and $F=1+\alpha t+\beta t^2+\gamma t^3+\cdots$.
Let $x=U_{-2187}$ and $s=V_{-2187}$. Use $w=V_0$ and
$D=V_{27}-sxU_{27}$ on mixed charts.

## Grid

The grid consists of the depth-32808 histories. The paired readings
at offsets 48 and 51 have zero sum, and
$$
U_{54}+V_{54}=V_6-V_{18}.
$$
To see this, align the two positive parts. Their substitution
multipliers agree because the origin difference 4374 is even and
divisible by 2187. The sum has raw support in multiples of nine,
and on this chart no negative term reaches the new offsets. In fact
the smallest magnitude of a negative offset with nonzero coefficient
is 243. The origins also have stride above 54. This proves the two
zero sums.

Compare the aligned sum at multiples of nine with B at multiples of
three. At corresponding positive indices $9j,3j$ the orientation
factors agree. The parameter multipliers after dividing strides by
nine and three are both $F^j$ through the required order in the
rescaled variable. Indeed the origin quotients 729 and 3645 are
multiples of 729 and coefficients are ternary. For $1\le j\le6$ the
raw entries $A_{9j}+B_{9j}+B_{3j}$ are
$(0,0,-x,0,0,B_6)$. The contribution of $-x$ at rescaled index six
is $-x[t^3]F^3=-x\alpha$. Thus the sum of the transformed series
there is $eB_6-x\alpha=V_6$, proving the formula.

As in RR24, at offset $3+3k$ the new coefficient of F at k enters
V with nonzero multiplier $-x$ from offset three, fixing earlier
readings. Hence k equal to 15, 16 and 17 gives three successive
free trits. Later parameters have no effect.

## Residual changes at 48 and 51

All raw exponents are multiples of three. Outside the grid the
positive supports up through 54 lie among the multiples of nine and
offset 51. Strides at zero and at negative offsets are multiples of
27. Thus the transformed pair at 48 vanishes. The pair at 51 equals
the raw pair because both absolute exponents there are even.

| Chart | Parents at 48 | $(U_{51},V_{51})$ | Sites at 51 |
|---|---:|---|---:|
| Opposite 32805 | 324 | $(0,0)$ | 324 |
| Special 32814 | 324 | $(0,0)$ | 324 |
| Equal 32805 | 24 | $(-x,x)$ | 24 |
| Mixed $w=0,\ D=0$ | 12 | $(0,-s)$ | 12 |
| Mixed $w=0,\ D=s$ | 12 | $(0,\pm s)$ | 24 |
| Mixed $w=0,\ D=-s$ | 12 | $(0,s)$ | 12 |

The raw check gives exactly two histories for each choice of signs
and $(D,V_{51})$ in the last three rows. By the [offset-27
pivots](../../rr21/carry/README.md), $U_{27}$ is free with D fixed.
All readings in each such row through 48 are determined by the signs,
D and $U_{27}$. Thus both signs in the fifth row occur at every
listed parent.

## Residual changes at 54

Use $a=-U_{54}-V_{18}+V_6$ and $b=U_{54}+V_{54}+V_{18}-V_6$.
This is an invertible linear change of the two new coordinates with
old coordinates retained.

| Chart | Parents at 51 | $(a,b)$ | Sites at 54 |
|---|---:|---|---:|
| Grid | 172,186,884 | $(a,0)$ | 516,560,652 |
| Opposite 32805 | 324 | $(a,0)$ | 972 |
| Special 32814 | 324 | $(0,b)$ | 972 |
| Equal 32805 | 24 | all pairs | 216 |
| Mixed $w=0,\ D\ne V_{51}$ | 36 | all pairs | 324 |
| Mixed $w=0,\ D=V_{51}=s,\ x=-s$ | 6 | $(a,0)$ | 18 |
| Mixed $w=0,\ D=V_{51}=s,\ x=s$ | 6 | $(a,a)$ | 18 |

On opposite 32805 the aligned sum at 9, 18, 36, 45 and 51 vanishes.
At 27 and 54 the raw sums are $-x$ and $-B_{18}$. Negative terms
at $-27$ cancel because their signs are opposite and the two origin
multipliers agree. On special 32814 the same positive entries hold
for A alone and both negative entries at $-27$ vanish. In both cases
the transformed value in question is
$-x\alpha-eB_{18}=-V_{18}$, since $B_9=x$. Also $V_6=0$. The
coefficient of F at degree five enters $V_{54}$ with pivot x from
offset nine. It does not occur earlier on these two charts, proving
the free directions.

For the remaining mixed rows the coefficient at $-27$ contributes
to 54. The two exponents divided by 27 are 242 and 404, each
congruent to $-1$ modulo nine. They give the same multiplier
$$
T=[t^3]F^{-1}=-\gamma+2\alpha\beta-\alpha^3.
$$
The raw positive support below 54 is confined to 27, 45 and 51.
The term at 45 vanishes on the zero-w row. On equal 32805 the term at 45 contributes as well. Its exponent divided by nine is
2 modulo three. Direct substitution therefore gives
$$
\begin{aligned}
U_{54}&=eA_{54}+xT+\alpha(A_{27}+2A_{45}-A_{51}),\\
V_{54}&=eB_{54}+sT+\alpha(B_{27}+2B_{45}-B_{51}).
\end{aligned}
$$
In particular
$$
V_{54}-sxU_{54}=e(B_{54}-sxA_{54})+\alpha
\big(D+2(B_{45}-sxA_{45})-(B_{51}-sxA_{51})\big).
$$
On equal 32805, $A_{45}=D$, $B_{45}=-D$, so the coefficient of
$\alpha$ simplifies to $D+2D+x=x$. On the zero-w rows it is
$D-V_{51}$. For fixed old data, $\alpha$ varies freely because
$\beta$ then recovers the prescribed $U_{27}$ with pivot $2x$.
Thus a nonzero coefficient makes the displayed difference free,
and $\gamma$ independently determines $U_{54}$ with pivot $-x$.
When $D=V_{51}=s$ the raw check gives $B_{54}=sxA_{54}$.
This leaves precisely $V_{54}=sxU_{54}$ and the final two lines
of the table since $V_6=V_{18}=0$ on these charts.

## Fiber multiplicities and replay

For cut c there are $56\cdot2\cdot3^{m}$ trials with $m=c/3-1$.
For n words with a common chart label, let o be one on the mixed
zero-w rows and two elsewhere. These are the distinguishable
orientations. In the zero-w line case the orientation term in the
displayed difference vanishes, and in the free case its translation
preserves the entire field. Thus neither can reveal the orientation.

With p free ternary pivots, each label gives $o3^p$ sites hit
$n(2/o)3^{m-p}$ times each. The grid has $p=m$. Opposite 32805 and
special 32814 have four pivots through 51 and five at 54. All other
rows have one pivot through 51, gaining one for a line and two for
a plane at 54. Each pivot has nonzero slope after fixing the
preceding parameters. Distinct labels are separated by the old
observations together with $V_{51}$ from cut 51 onward.

The [recorded counts](expected.txt) follow from these raw labels.
Run from the repository root with the compiled ghost executable.

```sh
set -eo pipefail
r=research/chapter19/rr25/carry
python3 -B "$r/check.py" "$ghost" | diff -u "$r/expected.txt" -
```
