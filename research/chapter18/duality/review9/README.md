# D9 · One linear reading at three heads and a five-unit explanation of 7054

Base `4a3ef22d95360e1f5dc652f12b6bd0bc33feb470` ·
[Forecast](prediction.md) `3e3afcf` · [Output](expected.txt)

These are research arguments with finite checks on [D7's seventeen-unit
domain](../orbit7/README.md), including arbitrary initial zeros.
No additional stops are used.

## Exact linear costs

Given the head i, allow a fixed list of ternary linear forms on
the [D8 signature](../orbit8/README.md#seventeen-units--sharp-cuts-and-fixed-slots-by-head).
Here a is the E head trit, b is the negative head ratio and z is
the canonical residual after normalization and elimination. Orient
the first nonzero odd residual slot to one if present. The output
is the depth offset r. Only readings of the completed signature
are priced.

| i | Relative cut | Individual slots | Linear forms | Read |
|---|---:|---:|---:|---|
| 7046 | 12807 | 3 | 2 | $b,\ z_{1368}-z_{1386}$ |
| 7054 | 12792 | 1 | 1 | $z_{1363}$ |
| 8036 | 11709 | 2 | 1 | $b+z_{486}-z_{756}$ |
| 8074 | 12149 | 3 | 1 | $z_{900}+z_{1080}+z_{1158}$ |

At 7046 return 0 if $b=2$. Otherwise return 459 for a zero
difference and 243 for a nonzero difference. On the other three
rows, the answers for a zero or nonzero reading are respectively
(243,162), (27,45) and (153,81). All selected residual slots are
even except 1363, which is tested only for vanishing. Thus the
same decoder works before the orientation choice, since reversal
only changes the signs on odd canonical slots. The forecast
overestimated the last cost.

[linear.py](linear.py) checks all decisions on D8's short replay,
which exhausts the 60 signatures by [D7's full count](../orbit7/expected.txt).
The D8 cuts are already necessary for the whole orbit and suffice
for these forms. Each head admits different answers, ruling out
cost zero. At 7046 compare the 19 pairs of unequal output among
the eight signatures. Record a column of differences for each
coordinate. The columns of b, 1368 and 1386 span every column,
and all 27 vectors in this span have a zero entry. Thus each linear
form confuses at least one pair, even with orientation fixed.
A decoder valid before choosing orientation must also work on
the oriented representatives.

## Why just two histories reach 243 at head 7054

Write t for the first unit, $j$ for unit eleven and $Z$ for the
indicator of **no** initial zeros. Use absolute unstripped
coefficients $A^{(n)}_k,B^{(n)}_k$ at n units. The four possible
strings, in replay order, are

~~~text
12211211111121222   12211211112121222
21122122222212111   21122122221212111
~~~

In the original parameter the centered K1 trit at offset 162 is
$$
 C_{162}=t A^{(5)}_{29}=Z-t.
$$
All earlier trits vanish. If this one vanishes, all remaining
trits before 243 vanish and $C_{243}=-tj$. Hence 243 occurs
precisely for the first two strings with zero initial zeros.
These are trits in word coordinates. No invariance of an
individual raw coefficient is needed.

### A small arithmetic certificate

[seed7054.py](seed7054.py) uses the [complete finite rows](../../../../exploration/finite-coverage.md#exact-finite-rows)
through inclusive degree 52. At 21 and 22 initial zeros the
**entire states** agree. Checking every representative gives
$$
 A^{(3)}_{11}=t(1+Z),\qquad B^{(3)}_{17}=2+2t,\qquad
 A^{(5)}_{29}=A^{(3)}_{11}+B^{(3)}_{17}=2+tZ,
 \qquad B^{(5)}_{47}=0.
$$
This isolates the dependence on the zero run in the first of
two earlier responses. The identities at these small scales use
the finite rows directly.

To see how this dependence survives, pull the centered graph
row back over the last six pairs using the [block calculation](../../blocks/README.md#the-row-and-its-valuation).
For $T f(t)=f(t^3)$ the resulting coefficients of the five-unit
tails centered at 27 and 45 are
$$
 tT^4(1-T-T^2+T^3),\qquad -tT^4(1-T-T^2+T^3).
$$
The [sparse correction formula](../../blocks/predict.py) is valid
below offset $54\cdot9=486$ for these rows. The replay checks
its shift inequalities at every pair. The correction first
contributes $-tj$ at 243. Thus no correction enters 162, and
only the $T^4$ terms there can contribute, from offsets
$162/81=2$ in the two centered tails. The same replay checks
the zero and first slots cancel and the linear contribution
through 243 is zero when the offset-two difference vanishes.
Negative silence follows from the sparse lists.

### Why these four cover this head

The small rows also give 17 stripped terms of both responses
at five units. Apply [the pair windows](../../realize/README.md#two-unit-steps)
at scales 9, 27 and 81 with output lengths 35, 89 and 251.
At each step the required input length is the larger of one
third rounded up and the output length minus twice the scale.
The first noncube offsets of the successive first responses are
34, 88 and 250 for every representative.

Now use [D8 equations (1)–(2)](../review8/README.md#two-transfers)
with its digit notation. The replay checks $qs=1$, $Qc=-1$ and
$\gamma\lambda+Qc\mu\ne0$ for the four strings. Therefore the
d row starts modulo cubes at $972+250=1222$ and the E head is
$5832+1222=7054$. These four strings alone supply $4\cdot968=3872$
D7 representatives, exhausting its recorded total for that head.
The small calculation proves their behavior independently of the
D7 counts. Exclusion of other strings uses that total.

## Replay

Run `bash replay.sh` here with Python 3, NumPy, C++17, GMP and
pkg-config. It generates the D8 short signature input and checks
both parts. For the arithmetic certificate alone run
`python3 -B seed7054.py`. The script needs no large row file.
