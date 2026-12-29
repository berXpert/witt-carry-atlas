# K9 · Four readings through 21 units and descent at thirteen

Paper III research note · [Forecast](prediction.md) · [Decoder](four.py)
· [Replay](replay.sh) · [Joint rotations](rotation.md) · [Roadmap](../ROADMAP.md)

**Exactly four fixed ternary linear forms beyond the signed ratio
recover contact on the entire [K8 domain](../k8/README.md).**
We also identify the filtered parent class detected by the
21-unit recovery and by six more branches per parent at 23 units.
These are research proofs with finite checks. The new 23-unit
results cover the specified families only.

## Nine-unit theorem

Use the [K1 entrance](../README.md) after arbitrary initial zeros
and a unit string. At nine units take A through 254 and B through
416 inclusive, keep x and ratio coefficients zero through four,
and measure before receiving the continuation. Readings are fixed
across all ratio fibers in the original word parameter. Return
the normalized offset r/M, centered C trit and
$J/d=(9+r/M)/378$. Use every tie and the nontie decision at
13, 15, 17, 19 and 21 units, then the [K2](../k2/README.md)
recognition convention. No interior zeros are allowed.

The independent cost minima at this sharp surplus-eleven cut are
ten individual coefficients, **four linear forms**, or two local
trits of unrestricted storage. Confinement to any of the nine
minimum coordinate covers costs five forms by K8. In particular
the old three-coordinate supplement was sharp with its four
preexisting forms held fixed. Here all four can change.

From contact-class with PYTHONPATH=k9:k8:k7:k5 use absolute indices.

~~~python
from four import save, decode
saved = save(A,B)
answer = decode(saved,suffix)
~~~

Use A at 216,234,240,242 through 254 and B at
378,396,402,405,408,411,414. Read each column code in base three,
low digit first, for the four entries of the linear map.

~~~
36 1 25 13 21 9 73 7 78 6 3 75 66 66 9 21 | 78 57 42 36 44 64 28
~~~

**Proof.** Within each of 118 signed ratio fibers take differences
of the full 186-coefficient readings with unequal K8 labels.
Normalize by the first nonzero entry. K8 explains why those
labels are necessary and sufficient, including common qualifying
witnesses. [Regeneration](certificate.py) checks the active
columns and obtains 6,201 directions. The first one, two, three
and four outputs leave 1,517, 451, 119 and zero directions in
the kernel. Thus equality of the measured keys implies equal
answers on every allowed continuation. The [lookup](table.json)
maps 1,032 measurements onto all 251 K8 states, retaining the
six supplied trits and two local trits. K6's [exclusion of three
forms](../k6/README.md#decoder-and-proof-of-optimality) applies
by restriction. K8 supplies the other minima.

### Finding the certificate

Direct search with a single ordering of all four-trit columns
was slow. Minimizing the surviving count alone also gave
unextendible partial candidates. We first looked for one scalar
reading leaving few constraints. For a candidate linear form l
one can count the zeros by summing
$(1+\omega^{l(d)}+\omega^{-l(d)})/3$ over the directions,
where $\omega$ is a primitive cube root of unity. A ternary
Fourier transform on the first eight and last seven positions
found the 1,517-direction cut also reached by local search.

Restrict to that hyperplane. Drop one pivot coordinate and
order its 22 coordinates by repeatedly looking for a hyperplane
containing many remaining directions. Random independent rows
suggested hyperplanes. Assign images in the three-trit target,
excluding the unique cancelling value at the last supported
coordinate of each direction. The successful branch yielded
the last three rows above after changing back to the original
basis. The short certificate tests the map directly. No optimal
first-row count or minimum support among four-form maps is claimed.

## A filtered class for the recovered parent trit

Take the four [D6 parents](../../duality/orbit6/README.md) after
arbitrary initial zeros. At this stop $M=729$ and $s=x$.
Use the projected pair in one common parameter, with relative
exclusive cut L at origins $4M,14M$. Write $Q_1$ for the
[K1 first Frobenius quotient](../README.md#how-much-frobenius-information-is-needed),
filtered by order. Form $R=[H]+t^{7290}[E]$ as in D6.
The shift is natural through L = 1458 since its substitution
error starts at relative order at least $782+729$.

Choose a tangent normalization of E to $2t^{3698}$ and apply
it to R, discarding cube slots. Denote the result by N. The
[D9 Lean normalizer](../../duality/formal9/README.md) constructs
the required jet for a chosen representative. The [D6 stabilizer
calculation](../../duality/orbit6/README.md#the-trit-residue)
is additionally needed for independence of that choice. Put
$j=11474$, $k=j+144=11618$ and let $\rho$ denote reversal.
On this family the following class belongs to
$F^k Q_1/F^{k+1}Q_1$:
$$
 \tau=\left[\frac{N+\rho N}{2}
      -t^j(1+t^{108}+t^{126})+t^k\right].
$$
The calibration is fixed across all four words. The D6 prefix
identity gives N through k as
$$
 t^j(1+t^{108}+t^{126}+x t^{135}+(C_{27}-1)t^{144})
$$
in word orientation. Every tangent stabilizer fixes this prefix.
Reversal exchanges the two orientations, killing the odd term
under averaging. Since k is even and prime to three, the graded
line survives both reversal and passage modulo cubes. Consequently
$\tau=C_{27}[t^k]$. Equivalently the difference from either
calibration $c[t^k]$ vanishes through k exactly for the matching
trit c. This gives a filtered comparison on the measured pair.
The order of $\tau$ itself is constant on the family.

The orientation line at $j+135$ recovers x for tangent changes.
Thus relative cut 1404 first recovers sign with orientation fixed,
and 1413 first recovers the parent trit even allowing reversal.
Sharpness follows by comparing the same normalized prefixes
one slot earlier, using opposite signs and then equal signs
with different trits. D6 gives the extension argument for unequal
face cuts. The pair of sign and trit recovers the whole strict
contact future on this family by [K8](../k8/README.md#d8-comparison-on-the-four-parents).
No single unoriented orbit recovers sign in general.

## Which signed tests descend?

Treat nontie as a distinct answer. For a fixed continuation the
full unlabeled D6 orbit suffices precisely when the answer agrees
on both pairs of equal trit and opposite sign. Necessity follows
from the D6 mergers at three zeros. Sufficiency follows from the
class above and independence from zero count. For the four inputs
the [replay](parents.py) gives these counts.

| Appended units | Constant including trit | Sign only, nonconstant | Both sign and parent trit needed | Depth descends with nontie | Common ties with signed descent |
|---:|---:|---:|---:|---:|---:|
| 2 | 0 | 4 | 0 | 0 | 0 |
| 4 | 2 | 14 | 0 | 4 | 2 |
| 6 | 2 | 62 | 0 | 8 | 2 |
| 8 | 28 | 226 | 2 | 48 | 28 |
| 10 | 66 | 946 | 12 | 146 | 66 |

There are no nonconstant signed tests depending only on the
parent trit in these rows. Knowing which sign to use, however,
turns the two silent branches at 21 units into direct readings
of $\tau$ and the twelve branches at 23 into readings of
$-\tau$. We identify graded lines by their displayed monomial
generators in word coordinates. The assertion concerns equality
of the output trits. It does not identify the entire transported
jets under substitution.

[D9](../../duality/orbit9/README.md) studies a different output,
the next full orbit or nontie given the parent orbit. Its six
fixed E forms through relative cut 1305 are optimal without
labels. With labels five versus six remains open. With labeled
D6 data and A length 1458 it needs B length 1942 raw or 1943
projected for joint-orbit recovery. In particular its 256/257
split is invisible to all the strict contact tests here. The
odd and even graded slots above suffice in the oriented model
without that additional precision.

## Frozen 23-unit experiment

At $M=177147$ take exclusive H cut $15M+13122$. The [sparse
enumeration](silent.cpp) finds 10,108 negative-silent strings.
For sign 2, on either parent, the complete silent list is

| Ten further units | r | C |
|---|---:|---|
| 1111212111, 1112212111 | 729 | $-C_{27}$ |
| 1211112121, 1211112221, 1212112121, 1212112221 | 243 | $-C_{27}$ |

For sign 1 interchange digits 1 and 2 throughout. All 24 strings
are checked at each of the 968 [D7 complete states](../../duality/orbit7/machine.cpp)
through degree 1943. Use the [K8 surplus proof](../k8/README.md#precision-audit)
starting with 972 stripped terms at eleven units. The evaluator
uses the same recurrence for one more pair, requests surplus
2187, and checks each hit below its proved precision. The
second representative and every later one agree with the first
on these branches. The complete zero state repeats at 967.
Direct sparse checks on all 1,024 continuations per parent
cover every other branch. Thus adding these tests keeps the
strict four-state quotient unchanged.

**Failure of general reuse.** With zero initial zeros the words
`12111111111212112122112` and `12111121111212112122112`
share the last fourteen digits and the K8 saved key `21200000`.
Their answers are $(459,1)$ and $(243,2)$ respectively. Direct
integer ghosts through 647 supply the nine-unit input and ghosts
through 1943 independently initialize the answer check. This
obstructs the old saved key. The full cut and a reindexed
decoder remain to be tested across all 23-unit ties. We leave
K2 recognition unchanged.

## Reproduction

From research/chapter18/contact-class run `bash k9/replay.sh`
with Python 3.9+, NumPy, C++17, pkg-config, GMP and assertions
enabled. An optional absolute path to a K6 binary row file reuses
its generation. The script verifies the four readings, rebuilds
the lookup, checks the [parent transcript](parents.txt) and
replays the [rotation controls](rotation.txt). The numerical
classifications are research results outside Lean.
