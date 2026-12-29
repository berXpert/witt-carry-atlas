# Synthetic Cohomology of Witt Carries V

## Intrinsic Arithmetic Measurements and Predictive Quotients

Research draft · [Series](README.md) · [Conventions](../synthesis/README.md#1-shared-conventions)

**Abstract.** A measurement sufficient for predicting the next
orbit can retain far more information than is required to predict
every future contact. We identify the relevant partitions on a
common arithmetic domain and compute their joint refinement.
For four parents the minimum horizon is four pairs with two
separate tests, ten with a trace and fourteen with one final reading.
For stable low actions we give a second comparison where one
carefully chosen input retains the entire reading.

We use the common notation of [S1 §1](../synthesis/README.md#1-shared-conventions).
In particular projections modulo cubes apply to completed jets.

## 1. When measurements agree

Specify a domain W, a common set S of allowed continuations,
and an output $T(w,u)$ for $u\in S$. Include a distinct symbol
for nontie and retain any eligibility or lower-bound messages
required by the theorem. Define
$$
 w\sim_T w'\quad\Longleftrightarrow\quad
 T(w,u)=T(w',u)\quad\text{for all }u\in S.
$$
Write $\Pi_T=W/{\sim_T}$. A measurement m, including its supplied
labels and parameter convention, suffices exactly when
$m(w)=m(w')$ implies $w\sim_T w'$. Indeed this makes the decoder
on the image well defined, and necessity follows by applying it.
Measurements carry the same information exactly when their
partitions agree. The joint measurement intersects their two
equivalence relations. For a fixed additional alphabet, the
minimum number of extra unrestricted ternary symbols given m is
$\lceil\log_3 b\rceil$, where b is the largest number of distinct
future classes meeting one m-fiber. Index those classes separately
in each fiber. This gives no bound for fixed linear readings.

When allowed continuations are closed under prefixing by a pair,
strict future equality persists after that pair wherever the
new histories are in the domain and the same tests are defined.
For a fixed horizon use only the remaining tests. Never infer
a transition on an orbit quotient from parameter invariance alone.

## 2. A common arithmetic example

Take all $0^z w$, $z\ge0$, with $M=729$ and

| w | $x=s$ | $\tau$ |
|---|---:|---:|
| 1211111121222 | 2 | 2 |
| 1211112121222 | 2 | 1 |
| 2122221212111 | 1 | 1 |
| 2122222212111 | 1 | 2 |

The table identifies w with $(x,\tau)$. Define
$q_{12}(z)=z-1$ for $z=6,9,12$, otherwise $\min(z,14)$.
Define $q_{256}(z)=z-1$ for $z=252,255$, otherwise $\min(z,257)$.

| Question | Data that classify the answer | States |
|---|---|---:|
| Next full projected orbit or nontie for every single pair, [D7](../duality/review7/README.md) | $(x,\tau,q_{256})$ | 1024 |
| Present labeled orbit, [D6](../duality/orbit6/README.md) | $(x,\tau,q_{12})$ | 48 |
| Present unlabeled orbit, D6 | $(\tau,q_{12})$ plus x only if $q_{12}<3$ | 30 |
| Strict contact at every later pair stop, [K11](../contact-class/k11/transport.md) | $(x,\tau)$ | 4 |

For D6 and D7 use the simultaneous $\Gamma$-orbit of E and H
modulo cubes at relative cut $2M$ from $4M,14M$ respectively,
using the child's own M at the child. For K11 use word-coordinate
continuations and output the normalized offset, centered trit
and normalized contact, or nontie. The all-length statement is
the graded transport theorem on these parents.

**Comparison theorem under D6, D7 and K11.** The first partition
refines the second because $q_{12}q_{256}=q_{12}$. The second
is exactly the joint partition of the last two. They each forget
at least one coordinate, and together recover the entire labeled
triple. Neither determines the other. Keep $\tau$ fixed at three
zeros and vary x, or keep w fixed and compare no initial zeros with one initial zero.
In particular the joint state count is 48, not the product 120.

Over the 48 labeled classes the numbers of next-orbit states are
one in 32 classes, two in 12 classes and 242 in four classes.
Indeed among the 256 representatives, eight $q_{12}$ values have
singleton fibers, three have two elements and the saturated class
has $256-8-6=242$. Repeat for the four suffixes. With labels removed
the maximum is 484. Thus the extra unrestricted costs are five
and six trits respectively, agreeing with [D8](../duality/orbit8/README.md).
Each strict contact future instead contains 256 next-orbit states.

**Witnesses.** Five and six zeros followed by 1211111121222 have
equal labeled parent orbits and all the same strict contact answers.
After 12 the projected child orbits first split at relative cut
3890 by D7. Conversely the first and fourth parents at three zeros
merge without labels, but a pair beginning in 2 is a nontie for
the first and a tie for the fourth.

### Shortest tests on the four parents

A test appends a fixed string of unit pairs in word coordinates.
A trace observes the response after each pair, continuing through
nonties. Only strict later stops count. With two tests one can
restart from the same parent. The horizon is the longest string
in pairs.

| Observations | Minimum horizon | Example |
|---|---:|---|
| Two final answers after restarting | 4 | `11211221` and `22122112` |
| One trace | 10 | `11211111112121121212` |
| One final answer | 14 | `2112122222211121121122122111` |

**Proof.** Within a sign, only a silent return can distinguish
the two values of $\tau$. By [III §4](III.md#4-primitive-transport-for-arbitrary-continuation-length)
its normalized offset is $27\cdot3^k/(729\cdot3^n)$ after n pairs
and its trit is $g_k\tau$, with $g_k$ nonzero. Thus a single final
answer separates all four exactly when both signs return silently
and the two orders k differ. Equal orders give the same two trits
in some order at the same offset.

For the displayed fourteen-pair example the two pulled rows give

| x | k | $g_k$ | $r/M$ | C trit |
|---|---:|---:|---:|---|
| 1 | 5 | 2 | $1/531441$ | $2\tau$ |
| 2 | 6 | 1 | $1/177147$ | $\tau$ |

The offset identifies x, after which the trit identifies $\tau$.
This applies to every initial zero count by the parent theorem.
In the trace example the ninth stop separates the two parents
with x = 1 and has a negative hit for x = 2. The tenth separates
the parents with x = 2. The ninth stop also distinguishes the signs.

For minimality, the [first search](../../audits/chapter18/returns.py)
matches forward and backward polynomial columns. The [second search](../synthesis/s2/forward.cpp)
propagates both signs directly on every one of the 357,913,940
nonempty strings through fourteen pairs. Neither sign returns
through three pairs. At four the [two S1 tests](../synthesis/expected.txt)
suffice. Through nine no trace has a return for both signs, even at
different stops. Four traces first do so at ten, each with a
one-sign return separating the signs. Through thirteen there is no
simultaneous return. The six at fourteen all have distinct orders
between signs. The [transcript](../synthesis/s2/expected.txt)
gives each witness and multiplier.

### A sufficient measurement can split a predictive class

Consider the [D13 relaxed readings](../duality/orbit13/README.md).
Keep the labeled parent and read five trits of E in the word
parameter. This yields 1,003 keys. Exactly 25 keys each contain
two possible answers, and all others contain one. Thus the
largest number of answers per key drops from 242 to two.
One further bit is necessary for this particular measurement.
Testing a fixed sixth form for zero on these keys suffices.

For instance, take suffix 1211111121222 with 30 or 78 initial
zeros. Both have the saturated parent and output 00220. The
sixth form takes values 0 and 1 respectively. In the other
direction, 251 and 252 initial zeros on that suffix give the
same next-orbit answer but distinct outputs 12201 and 12210.
Consequently the unrefined measurement and the next-orbit
partition are incomparable. The refined measurement strictly
refines the predictive partition, with 1,028 keys for 1,024
answers. The four extra keys come from splitting 251 and 252
once per suffix.

There is also a restriction on changing the code. Center the
five outputs by subtracting the value at 257 within each suffix.
Fix the [D12](../duality/orbit12/README.md) centered values only
from 67 onward. Among common linear readings at that same cut,
there is exactly one separated extension of these values through
37 and none through 36, by the D13 finite enumeration. This
obstruction concerns the chosen readings. The five-trit
information bound in §2 allows an arbitrary encoding per parent.
[Paper IV §8](IV.md#a-bound-on-reusing-readings) further shows
that every nonzero direction of each of the three tested output
spaces must change in any common five-trit solution.

## 3. What carries across domains?

[Paper II §§44–47](../synthetic2/README.md#44-the-graph-of-a-reading)
gives another instance of §1. Fix j and the terminal constant
in the stable signed model. On legal ratios through j+1, the
ratio, its low action at width j and the output at the specified
single probe induce the same partition. The forward implication
uses [Reverse45](../formal45/README.md), the reverse uses the
research proof in §46. Evaluating an arbitrary probe need not
separate ratios. Arithmetic access to the chosen input needs
prefix support. This comparison does not identify those ratios
with the four D6 parents.

Likewise the [Cycle 45](../contact45/README.md) common cut 25586
concerns already constructed jets after one interior zero, and
[K11's 265 states](../contact-class/k11/README.md) concern a
nine-unit entrance with a finite decoder and later recognition
rules. Neither count belongs in the four-parent table.

## 4. The width of a faithful measurement

In the stable model let j be the suffix length. The chosen output
at width j determines the ratio by [Reverse46](../formal46/README.md).
Even the full action needs at least j−4 slots for
$j=2\cdot3^r+4$, by [Paper II §48](../synthetic2/README.md#48-a-lower-bound-even-with-every-probe).
Indeed two different paths insert a high power of a two-step loop
on opposite sides of a bridge. Both loop powers act trivially
through slot j−5. Thus equality of partitions at sufficient
precision can conceal a large cost in the filtration.

At the nine-unit entrance [Paper III §6](III.md#6-exact-finite-contact)
gives exactly 291 predictive states through 27 units, up from 272
through 25. Even when the encoder may discard the signed ratio,
the answers at 13, 15 and 17 recover it. The whole label needs six
unrestricted trits. Conditional on the ratio, the maximum fiber
grows from nine to twelve and the additional storage from two
trits to three. The same five linear readings beyond the ratio
still suffice. These counts use a finite list of exact stops and
later K2 recognition. The four-parent comparison in §2 uses strict
continuations of arbitrary length on a different domain.

The [S1 replay](../synthesis/README.md#replay-and-evidence)
checks the four representative maps and finite continuations.

## 5. Two ways a measurement can fall short

In [III §8](III.md#8-a-sign-that-added-precision-cannot-recover-uniformly)
the target is the next tie. Even when both H and E are available
at any preassigned precision, 28 classes admit opposite answers.
A coefficient of A taken in the same parameter suffices in every
case. In the language of §1 the largest conditional fiber for the
binary target still has size two.

For [II §§50–51](../synthetic2/README.md#50-exact-width-for-a-moving-bridge)
fix the signed terminal and ask for the entire stable ratio. At
length twenty the action at width eight separates the answers.
Every choice of one common input at that width fails to distinguish
two answers within some terminal group. The group can depend
on the chosen input. Two inputs chosen before knowing the terminal
suffice. Alternatively a single input at width nine suffices.
Here the additional reading and the increase in precision both
work. This distinction disappears on the moving-bridge subfamily
where every probe induces precisely the same congruence on positions
at each width.
