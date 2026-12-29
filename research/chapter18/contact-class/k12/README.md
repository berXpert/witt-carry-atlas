# K12 · Exact 25-unit contact and the first nonlinear correction

Paper III research note · [Prediction](prediction.md) at `12b74f8` ·
[Theorem for arbitrary lengths](nonlinear.md) · [Decoder](contact25.py) ·
[Checks](results.txt) · [Roadmap](../ROADMAP.md)

**Exactly 272 states retaining the signed ratio suffice and are
necessary through 25 units.** Seven K11 states each split in two.
The same five fixed linear readings still work. Separately, at
380 of 512 nine-unit prefixes with positive initial zero count,
the primitive comparison and its first nonlinear correction
determine exact contact at every later pair stop.

These are research proofs with finite checks using the chapter
response windows. The [S1 handoff](../../synthesis/series.md)
places the graph complex and contact transfer before these
results. We work in word coordinates with arbitrary initial
zeros and unit pairs only. The interior-zero problem has a
different entrance and remains separate.

## The graph decision and its finite decoder

Use the [S1 graph complex](../../synthesis/README.md#2-one-graph-two-kinds-of-obstruction-and-their-duals)
at exclusive precision N, retaining $\lceil N/3\rceil$ slots
on the Frobenius input. On a tie the graph class represented
by $(E,V)$ has image $H=V+E^3$. The filtration of this class
gives the first raw degree h, including cube slots. Report
$r=h-15M$, $\tau=sx[t^h]H$ and, by the [transfer](../../contact11/README.md),
$J/d=(9+r/M)/378$. At 25 units take $M=531441$ and
$N=15M+39366$. The largest observed r is **37,179**, attained
by twelve strings without initial zeros and eight with any
positive count.

Keep the [K11 domain](../k11/README.md), adding all ties and
nonties at 25 units. Keep K2 recognition for later stops.
From contact-class use PYTHONPATH=k12:k11:k10:k9:k8:k7:k5
with genuine A through 254 and B through 416 inclusive.

~~~python
from contact25 import save, decode
state = save(A,B)
answer = decode(state,suffix)
~~~

This returns $(r/M,\tau,J/d)$ or the earlier domain messages.
Use `legacy=True` to retain the earlier recognition convention.
The [lookup](table.json) uses the six signed ratio trits followed
by two local trits. A state maps to its K11 state and a dictionary
of silent suffixes. The 118 signed ratios determine the sparse
series through degree thirteen. The [K4 update](../k4/future.py)
therefore handles all negative hits and nonties.

For example start without zeros. Prefixes `212112222` and
`212122222` both had state `11221000`. Append
`2111212211121222`. The offsets are both 729 and the trits
are 2 and 1 respectively. The [transcript](results.txt)
gives a witness for every split.

## Certifying the new answers

The sparse enumeration specializes [K9](../k9/silent.cpp) to
thirteen slots. Exactly 33,052 of the $2^{25}$ strings give a
tie with every negative comparison zero. The rows below count
strings still requiring a decision. Each positive-count entry
covers the entire positive chain.

| After this check | No zeros | Positive zeros |
|---|---:|---:|
| Negative tests | 33,052 | 33,052 |
| Primitive row, first boundary and K2 | 2,070 | 1,448 |
| Nonlinear correction through twice the boundary | 188 | 8 |
| Further pair calculation | 0 | 0 |

The [boundary check](boundary.py) retains all 640 eligible
answers in each column, testing consistency before replacement.
The [layer calculation](layer.py) uses the theorem and compares
all distinct jets over K6's complete chain. The 23-unit control
has 20,216 entries. The first boundary decides 19,210, the next
layer decides 994 more, and the other twelve have later hits as
predicted.

For the remaining cases [finish.py](finish.py) certifies
[direct propagation](deep.cpp). The following lengths are
exclusive. For zero initial zeros take integer ghosts through
degree 1943 on sixteen eleven-unit prefixes. At m = 243 this
gives 972 terms in both stripped rows. For a miss through
offset L request $n=\min(39366,2L)$ at the final stop. For
the eight positive misses start with all distinct K6 inputs
at nine units, 944 comparisons in total. One pair gives 486
exact terms at m = 243. Here $L=13122$. Request 19683, retaining
the nonlinear step at 243 and using the linear recurrence
from 729 onwards. All eight hit at 17496.

In both calculations apply the [K11 error test](../k11/README.md#how-the-missing-precision-is-recovered)
with seven pairs from eleven units. Start with surpluses
729 or 243 respectively. At each full step cap at
$\min(n,3m)$ and use the two remainder bounds
$\min(n,3m,g+2m/3)$ and $\min(n,3m,2m+g)$ for g the
smaller input surplus. At each linear step use $m/3,m$.
For the ordinary calculation switch to linear when $m\ge3n$.
The early switch in the eight positive cases is justified by
the downstream row valuations. Require the first hit strictly
below every transported error order. The replay also checks
each of the 3,322 layer hits directly at zero or one initial
zero, requesting one more than the predicted offset.

## Separation and exclusions

[Assembly](assemble25.py) checks the full cut and the K8
five readings independently before accepting each lookup.
All 1,082 full cuts and all 1,069 measurement keys give
unambiguous answers. Two different labels over the same
ratio differ either on a K11 witness or on a common silent
suffix. Thus the state count is sharp in the ratio-retaining
model. The maximum fiber has nine states. The K11 lower
bounds persist by restriction.

| Additional cost | Result |
|---|---:|
| Stored trits | 2 |
| Individual coefficients | 10 |
| Forms on any minimum coordinate cover | 5 |
| Unrestricted fixed linear forms | 4 or 5 |

The 6,383 conflict directions preserve all nine minimum
supports and the nine K11 five-form certificates. K9's four
readings still miss three directions. A250 and A252 remain
the only single-coordinate repairs. The unrestricted linear
minimum is open.

**Seven first readings excluded.** On K11 alone no successful
four-form map has a row space containing any of the seven
scalars in [flags.txt](flags.txt), including K9's first row.
This strengthens the earlier bounded search. The candidates
were selected for leaving few directions in their kernels,
with no optimality claim for that choice.

Each block of 23 lines starts with the proposed scalar and
completes it to a basis of the dual input space. Low-count
hyperplanes suggested the ordering of the remaining rows.
[Verification](flags.py) checks invertibility over the field
and projects the 6,343 K11 directions annihilated by the
first reading into the last 22 coordinates. A four-form map
containing this scalar can be put in that form by changing
output basis. It would give a three-trit map avoiding zero
on every remaining direction.

The [exhaustion](flags.cpp) assigns images in order. For a
direction with last nonzero coordinate k exclude the value
$-d_k\sum_{j<k}d_j L_j$ for image $L_k$. Six-coordinate
partial sums accelerate this test. Up to output basis change
keep all values in the current span and one representative
outside it. This loses no solution because an automorphism
fixing the span pointwise can send any exterior vector to the
next basis vector. The [counts](flags.out.txt) reach zero
at dimension 22 in every search.

## Comparison with D12 and verification

[D12](../../duality/orbit12/README.md) integrated at `8830ca8`.
For the labeled E measurement, five trits work for at least
37 initial zeros. A binary zero test completes that construction
globally. On the [oriented normalized classes](../../duality/review12/README.md)
seven trits are optimal, using 70 slots plus orientation.
These results predict the next full orbit. The [four D6 contact
states](../k11/transport.md) still suffice at arbitrary lengths.
[Astra Lean](../../duality/formal12/README.md) proves the absolute
window action and a kernel test on at most two noncube columns.
The nonlinear correction and finite decoder here are outside Lean.

Run `bash k12/replay.sh` from contact-class with Python 3.9+,
NumPy, C++17, GMP, pkg-config and assertions enabled. An optional
absolute K6 row path reuses the earlier row generation. The
replay regenerates the 25-unit answers, compares the decoder,
checks the K11 controls and reruns all seven exclusions.
