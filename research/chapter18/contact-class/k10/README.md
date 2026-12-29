# K10 · Contact at 23 units and transport of the even class

Paper III research note · [Forecast](prediction.md) at `cfabdfb` ·
[Counts](results.txt) · [Decoder](contact23.py) · [Rotations](rotation.md)

Take the [K9 domain](../k9/README.md), including K2 recognition
at late stops. Add the 23-unit decision with $M=177147$ and
exclusive H cut $15M+13122$. Use the same signed ratio and
the same nine-unit cuts (A through 254 and B through 416).
All coefficients use the original word parameter. There are no
interior zeros. The following are research proofs with finite checks.

| Added decision | Initial zeros | States retaining ratio | K8 saved keys splitting | K9 four readings splitting | K8 five readings splitting | Full cuts splitting |
|---|---|---:|---:|---:|---:|---:|
| Exact below 729, also exact on K2, otherwise report the lower bound | arbitrary | 257 | 6 | 0 | 0 | 0 |
| Exact throughout the window | zero or one | 265 | 12 | 1 | 0 | 0 |

For the second row, after **one** initial zero these words have
common fourteen-unit tail and K9 measurement `1212122010`.

| Unit string | Offset | C |
|---|---:|---:|
| 21111121121122221212111 | 4374 | 2 |
| 22221221121122221212111 | 4374 | 1 |

Thus the old four readings fail even though the distinguishing
outputs have equal filtration. This also rules out those readings
on the unrestricted exact problem. The five readings work after
reindexing on the second row. Sufficiency of the full cut for
unrestricted **exact** contact remains open.

## Using the two tables

From contact-class with PYTHONPATH=k10:k9:k8:k7:k5 use

~~~python
from contact23 import save, decode
saved = save(A,B)                 # arbitrary initial zeros
answer = decode(saved,suffix)
exact = save(A,B,small=True)      # only for zero or one initial zero
answer = decode(exact,suffix)
~~~

The mode is fixed in advance. Return $(r/M,C,(9+r/M)/378)$,
`nontie`, or `offset >= 729` at this stop. Use `legacy=True`
for the old recognition convention at 21 and 23. For each
mode the [table](table.json) uses two local trits above the
six supplied ones. The largest fiber has nine states in both
modes, so this storage is sharp.

**Proof.** [K9's sparse enumeration](../k9/silent.cpp) tests
all $2^{23}$ strings. Exactly 10,108 ties survive the negative
slots, including the 24 over the D6 parents. K4's ratio update
decides all other strings. The [assembly](build23.py) checks
that the ratio through degree twelve is determined by the
supplied six trits, then appends each silent suffix dictionary
to the old state. Equal ratio gives the same silent suffix set.
Distinct dictionaries have a common tie distinguishing them.
The earlier states remain necessary by the K8 witnesses
(the two initial counts already realize every old state and
K8 answers depend only on zero versus positive). Grouping by
each observation gives the displayed counts. In particular the
two tables retain K2 eligibility even at the new stop.

## Precision and the remaining tail

Use [K8 surplus propagation](../k8/README.md#precision-audit).
At each starting scale m use stripped rows of length 4m. One
pair gives exact length 6m and surplus 3m. Then propagate the
two separate error bounds including the cancellation test.
A hit is used only strictly below both bounds. For a miss the
printed surplus is an inclusive lower bound. K2 answers replace
the corresponding entries after checking compatibility.

| Units at input | Inclusive ghost cut | Scale S | Rows | Requested surplus | Zero counts |
|---:|---:|---:|---:|---:|---|
| 9 | 647 | 243 | 12 | 729 | 0 through stationary 319 |
| 11 | 1943 | 729 | 14 | 2187 | 0, 1 |
| 13 | 5831 | 2187 | 16 | 6561 | 0, 1 |
| 15 | 17495 | 6561 | 18 | 13122 | 0, 1 |

The [finite row rule](../../../../exploration/finite-coverage.md#exact-finite-rows)
gives these scales and lengths. At the largest cut the last
cubing uses modulus $3^{19}$ and the scaled numerator fits in
64 bits. Convolution uses the packed GMP routine. The first
line checks all 3,234,560 cases after deduplicating identical
inputs. All positive counts agree at this precision. There are
640 K2 answers per count. After these replacements 2,608
zero-count and 2,048 positive-count entries return the bound,
covering 2,616 different strings. For **two or more** initial
zeros only the latter 2,048 need further consideration, with
[K9's parent results](../k9/README.md#frozen-23-unit-experiment)
also available separately.

For zero and one, start the second line on all 1,100 eleven-unit
prefixes. After K2, 388 strings require the third line (112
prefixes), then eight the fourth (four prefixes). All resolve.
The largest offset is 12,393. The final eight zero-count
entries include 7,047 and 7,614. No inference from agreement of
the first two zero counts is used to extend the deeper answers.

## Rigidity of the K9 kernel

**Any rank-one change of the four readings preserving K8
separation leaves their kernel unchanged.** In particular
none can drop a column or repair the displayed split. Two
distinct successful four-dimensional row spaces intersect in
dimension at most two if one of them is K9, since three common
rows would permit a rank-one change after aligning bases.

Let L be K9's surjection and D its 6,201 projective conflicts.
For each of the 40 output lines fix generator v and orient
every d mapping to that line so $Ld=v$. A modification
$L-v\ell$ succeeds precisely when $\ell(d)\ne1$ on this
list. The [exhaustion](support.py) finds rank 20 for each
list. Its span is therefore the entire inverse image of the
line. Change coordinates by column operations and enumerate
linear functionals there one trit at a time, rejecting each
forbidden value when its last coordinate is assigned.
Exactly two restrictions survive in every case. They must
be the constant values zero and two on the oriented list,
both obtained by composing L with a functional. Thus every
survivor kills the old kernel and the induced output map is
invertible. Minimum support under larger changes remains open.

## Why the graded trit changes sign

At the [K9 parent](../k9/README.md#a-filtered-class-for-the-recovered-parent-trit)
put $m=729$, $s=x$, and let A,B here denote the **centered**
series of the stripped responses, starting at relative m.
Write U for substitution $t\mapsto t^3$. In the needed parent
range the contact row is
$$
 P=x((2+U)A+(1+U)B).
$$
The [check](check.py) uses K6 rows and two pair steps to verify
that A,B vanish through degree three, P vanishes below 27
and its degree-27 value is the trit of the even class $\tau$.
Only surplus 28 is needed. In particular $A_9=B_9$.

The result holds for any input with these gaps, signs and
leading row, assuming the same sparse gap and negative silence
on the indicated branches. At a pair p,q set $z=s-p$, update
$s\leftarrow z$ and multiply the column by
$$
 T=\begin{pmatrix}U+px(1+qz)&qz\\pxU&U\end{pmatrix}.
$$
For x = 2 use the following continuations. For x = 1 interchange
digits. Multiply in application order and finish with the row
$(2x+sU,s+xU)$ at the final s.

| Continuations | Output through the indicated degree | Degree |
|---|---|---:|
| 11211221 | $U^2 P$ | 243 |
| 1211112121, 1211112221, 1212112121, 1212112221 | $-U^2 P$ | 243 |
| 1111212111, 1112212111 | $-U^3 P$ | 729 |

Here is a short polynomial verification. Read the product
backwards. The row just after the first pair is divisible
componentwise by $(U^2,U)$, and for the last line its first
component just after the second pair is divisible by U.
This legitimizes the linear rule at the boundary. At the
first step the nonlinear errors begin at offsets 243 and 729
respectively by the pair gap and cubing. At the second they
begin at 729 and 2187. Later the linear rule holds throughout
the required interval. After subtracting the displayed row,
the first two differences are divisible by $U^3$ with
opposite coefficients there. They vanish through 243 by the
gap and $A_9=B_9$. The last difference is divisible by $U^5$,
hence vanishes through 729. The check multiplies all fourteen
rows. This explains the sign on the graded lines without
requiring equality of the transported full jets.

[D10](../../duality/orbit10/README.md), integrated at `29d876f`,
predicts a full child orbit. Its six unlabeled E readings now
use 122 positions, and five labeled readings would require at
least twelve. The [response cuts](../../duality/review10/README.md)
are 1456 and 1942 raw, rising to 1457 and 1943 if either is
projected. The strict tests above still use only sign and
parent trit. [Astra Lean](../../duality/formal10/README.md)
proved an initial stabilizer count and first change. The
contact transport and classifications here remain outside Lean.

## Reproduction

Run `bash k10/replay.sh` from contact-class with Python 3.9+,
NumPy, C++17, pkg-config, GMP and assertions enabled. Optional
arguments are the K6 binary rows and then the first-pass JSON
from `build23.py first`. The script specializes D7's machine
and K8's evaluator to the displayed widths and compares the
reconstructed lookup and transcripts.
