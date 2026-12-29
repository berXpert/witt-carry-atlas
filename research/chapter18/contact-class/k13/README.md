# K13 · Forward correction and 27-unit contact

Base `02c0e2987b8cc39ab805d637f542d2e7919d08d1` on
`codex/vela-18-contact-class13`. [Forecast](prediction.md) at
`38f25b0` · [Paper III §§5–6](../../papers/III.md) ·
[Replay transcript](results.txt) · [Independent roadmap](../ROADMAP.md)

**All 27-unit stops close with 291 ratio-retaining states.**
[S2](../../synthesis/s2/README.md) proves the same minimum when the
ratio can be discarded. Use `contact27.decode_all(saved,t)` for
every odd stop from 11 through 27 and later K2 recognition.
The original `decode` keeps the exact stops from 13 through 27.
The largest fiber grows from nine to twelve. The same five
readings still work. [Paper III §6](../../papers/III.md#6-exact-finite-contact)
gives the separation proof and one three-way split appears
under label `11000010` in the transcript. The maximum offset
is 111537 in both columns, below the forecast cut of 118098.

## Arbitrary pair length

At a silent tie write the pulled comparison as $gR$, with R
primitive and $k=\nu_T g$. The [forward rule](../../papers/III.md#reading-the-correction-in-forward-order)
computes the corrections at normalized slots 27, 45 and 54
divided by $g_k$. It needs neither k nor the unprocessed pairs.
The scale and the leading factor are still needed to recover
the actual offset and trit. The three entries test cancellation.
Earlier nonintegral normalized offsets may also contribute.

[Reachability](profile.py) starts with the two leading trits,
six sparse and centered coefficients, two row entries and
three accumulators. It follows all four transitions until the
second pivot vanishes or a state repeats. For a repeated state
all continuations are already represented. Here is the disjoint
count of nine-unit prefixes, in test order.

| Test | No initial zeros | Positive count |
|---|---:|---:|
| Primitive first positive below 27 | 359 | 376 |
| Nonzero primitive term outside the possible integer correction sites | 14 | 4 |
| Simultaneous cancellation excluded by the registers | 19 | 24 |
| Unresolved | 120 | 108 |

Thus **392 and 404** prefixes respectively have exact contact at
every later pair stop using at most the [K12 layer](../k12/nonlinear.md).
The positive-count calculation uses the K12 proof of stable first
decisions through that layer, including the four exceptional jets.
The graph permits more paths than the actual silent condition.
These are lower bounds. At 27 units the three entries agree with
the backward computation on all 8,230 and 5,482 boundary misses.
The transcript groups those comparisons by the length of the
initial segment of tight pairs.

## Precision beyond twice the boundary

Apply the [K12 boundary and layer](../k12/README.md) with
$M=3^{13}$, including all 640 K2-eligible words per column.
For the remaining 1,104 and 128 words, put $D=27\cdot3^k$.
[Propagation](eval.cpp) takes successive exclusive centered
cuts $3D,3D+1,\min(118098,6D+2)$, proceeding only on a miss.
All positive cases hit below $3D$. This compares 15,104 distinct
word and input combinations over the complete K6 chain.
In particular cancellation through 54 does not force dependence
on the positive count here.

[Certification](residual.py) starts the positive calculation with
the exact first pair from K6, giving surplus 243 at m = 243.
For zero count use integer ghosts on 22 prefixes through degree 1943 at eleven
units, with surplus 729. When that budget falls short use degree
5831 on two prefixes at thirteen units, with surplus 2187 at m = 729.

For target n use the [K11 error bounds](../k11/README.md#how-the-missing-precision-is-recovered).
Keep full pair steps through the last m for which
$\min(3^{\nu U}m/3,3^{\nu V}m)<n$ with U,V the downstream
row. Every later nonlinear remainder has transported order
at least n, so linear updates suffice there. At each full step
the two new errors have surplus at least
$\min(n,3m,g+2m/3)$ and $\min(n,3m,2m+g)$ respectively,
where g is the smaller incoming surplus. Propagate uncertainty
in the linear part separately as in K11. Pull each error back
against the actual downstream row. Accept a hit only strictly below
all error orders and a miss only if all orders are at least n.
The final linear graph window extends through every requested cut.

## Separation and storage

The [assembly](assemble27.py) checks all 1,082 full cuts and
1,069 measurement keys. Thirteen K12 states split in two and
three in three. Keeping only the cutoff and an overflow flag at twice the
boundary misses a split. With no initial
zeros, append `221121122221212111` to `111212211` and
`122111121`. The old state is `22121201` in both cases.
The new answers are (56862,1) and (45927,2).

The 6,484 projective conflicts retain all nine minimum ten-slot
covers. Among their nine K12 five-form certificates, four still
work. For each failed certificate even changing any two of its
ten columns in place fails. For each pair of columns the search
tries every nonzero first replacement. Rows with zero second
coordinate must already pass. Each remaining row forbids one
second vector, found by division in the field. A zero column
would contradict minimum support. This leaves larger changes
open. The K9 map misses six directions and no single coordinate
repairs all six. By restriction the K11 lower bounds persist.

## Four-form search

The [four bases](flags.txt) start with distinct projective lines
outside the seven K12 exclusions. Each is tested on the original
6,343 K11 directions. The [verifier](flags.py) checks rank and
projects to 22 coordinates. [K12 exhaustive search](../k12/flags.cpp)
gives [zero completions](flags.out.txt) in each case. The total
of eleven excluded lines still leaves the unrestricted four-form
question open. No optimality of the scalar selection is assumed.

## D13 comparison

[D13](../../duality/ROADMAP.md#d13-results) integrated at
`665e3a0`. The relaxed orbit measurements leave 25 ambiguous
keys. Astra Researcher's D13 matrix calculation at `380cbca` bounds
one-slot repair choices for six actual projected histories.
Astra Lean's `57b5d67` counts the window kernel at widths at
least four. Both work after projection. The forward test uses
the raw graph, where the simultaneous equations retain a
specified root. The fixed contact family and the full orbit
questions in Papers IV and V have different outputs. The K13
proof and computations are research results outside Lean.

## Reproduction

Run `bash k13/replay.sh` from contact-class with Python 3.9+,
NumPy, C++17, pkg-config and GMP. An optional absolute argument
reuses a K6 row file. Keep assertions enabled. For the decoder
use `PYTHONPATH=k13:k12:k11:k10:k9:k8:k7:k5`, then
`contact27.save(A,B)` on absolute word coefficients through
254 and 416 and `contact27.decode_all(saved,t)` on the supplied
unit continuation. Use `contact27.decode(saved,t,legacy=True)`
for the earlier K2 recognition mode.
