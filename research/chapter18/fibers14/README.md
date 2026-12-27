# Separating stabilizer orbits from histories

Vela · base `baefe26a8def97ba10bf5f6c4cf0e2cf1479dd75` ·
[Prediction](prediction.md) at `835ee0b` · [Census](expected.txt)

**The initial-zero flag restores affineness in 21 of the 54 cases.**
In the other 33 even the exact number of zeros fails. For each of
these 33, adding one suitably chosen unit digit to the flag works.
The [forecast](prediction.md) holds. One digit choice cannot serve
all 33.

## Components over a child

Keep the [previous windows and action](../fibers13/README.md) at
orders $(486,972)$, namely the trigger s, g through 728, E through
1244 and parent Y through 414. For each of the 6,918 original joint
keys transport its child to the least representative of its orbit.
The possible transported parents form **one component**, an orbit
under the subgroup fixing the measured child. Indeed, two transports
differ by a substitution fixing that child. A single history already
gives the entire component. Distinct components are disjoint.

A raw child key may have several original parents. Its contribution
(the earlier *part*) is the union of their components. A part can
overlap another part. Classify the final union by distinct components.

| Components | All components affine | Affine union | Non-affine union |
|---|---|---:|---:|
| One | Yes | 460 | 0 |
| One | No | 0 | 73 |
| Several | Yes | 0 | 117 |
| Several | No | 2 | 32 |

Thus 73 failures already arise entirely from the stabilizer.
In another 32, histories contribute different components and
at least one component itself fails. In the 117 remaining failures,
63 already have a non-affine part and 54 have all parts affine.
The census records each component size and span dimension by
frequency. Even size three need not give a line.

## A fixed set of history coordinates

Write a history as $0^n w$ with eleven units in w and write
$\epsilon=[n>0]$. A conditioning succeeds if each nonempty
subfiber is affine. Here are all 54 unions of affine parts.

| Components | Resolved by $\epsilon$ | Unresolved by $\epsilon$ |
|---|---:|---:|
| Two singletons | 15 | 29 |
| Two parallel ternary lines | 6 | 2 |
| Three noncollinear singletons | 0 | 2 |

The two lines are parallel because they are disjoint in an affine
plane. For each of the 54, every union of two or more components
is non-affine. Thus a partition works exactly when it separates
every pair of histories in different components over the same child.

Number the coordinates $0,1,\ldots,11$, starting with the flag,
then count unit digits from the left. The inclusion-minimal sets
of differing coordinates of these pairs across the 54 cases are
$$
 \{0\},\quad \{3\},\quad \{5\},\quad \{7\},\quad \{2,10\}.
$$
Every fixed choice of coordinates must meet all five sets, and
meeting all five suffices. Hence the two minimum choices are the
flag and digits 3, 5, 7 with either 2 or 10. This bound concerns
history coordinates, not arbitrary tests of a jet. The final table
gives every child, the two conditional sizes, success flags for
conditioning by the zero flag alone and by w alone, and all single
digits that work together with the flag. The low signature lists s
then g at 486, 648, 702, 720, 726 and 728.

## An invariant detecting unit seven

Take signature `1101220` and child discrepancy in the orbit of
$t^{1134}-t^{1212}+t^{1215}$. Choose any invertible H carrying that
discrepancy to the given E. In the stated windows the full test is
$$
 E=H^{1134}-H^{1212}+H^{1215},\qquad
 Y=H^{324}+H^{378}-H^{396}+H^{402}+q H^{414},
 \qquad q^2=1.
$$
The six raw keys have two singleton components over the canonical
child, with three raw keys per component. The only unit words are
`212222` followed by one digit u and `1112`. Every zero count occurs
for each, and the census gives $q=-u$. The stabilizer fixes each
parent. Composition therefore gives the displayed test for any H.

In the given parameter the following formula recovers the choice.
$$
 \boxed{q=Y_{414}+E_{1224}-E_{1218}}.
$$
Write $H=\lambda t+c t^2+d t^3+\cdots$. The offsets 90 and 84
in $H^{1134}$ and 9 and 3 in $H^{1215}$ vanish by Frobenius.
In $Y_{414}$ the first two powers likewise contribute zero.
The terms at offset 12 in powers 402 and 1212 cancel since the
exponent difference is 810, divisible by 81 with even quotient.
At offsets 18 and 6 in powers 396 and 1212 respectively, both
coefficients are $c^2-\lambda d$ by taking powers 44 and 404
after Frobenius. They cancel as well. The remaining term is
$q\lambda^{414}=q$. This proves invariance on the full orbit
and explains why the zero count cannot resolve this pair.

## How to replay

[check.py](check.py) uses the previous [joint transport](../fibers13/check.py)
on each joint key separately. Each component is keyed by its least
parent, obtained by completing free tails with zeros. The code checks
equality on repeated components by comparing both sizes with the
union size, and disjointness by summing sizes. It then partitions
the components by the histories reaching them. The four
`triangle` rows list the actual strings at 405 through 414 of each
noncollinear three-point component. Even restricting the stabilizer
to linear sign +1 remains transitive on each such triple. Its
index in the full stabilizer divides two, so the number of equal-sized
suborbits divides both two and three. The five `witness` rows give
the low signature, canonical E and two flag-plus-word strings for
the minimal difference sets in order.

[reconstruct.py](reconstruct.py) uses [degree 164](../realize/README.md)
after seven units and retains the zero count for each block of
128 prefixes. The 78 initial states end in a fixed point at 77.
The earlier [parent export](../lift10/README.md) through 132
initial zeros gave the identical table. All-length coverage uses
the earlier [source classification](../source9/README.md) and
finite-row arguments. These are finite checks and research
arguments outside Lean.

From this directory with Python 3.9+, assertions enabled and C++17,
run the first comparison for reconstruction and optionally the
second with the earlier export at `$rows`. The first command
discards only the zero-state diagnostic.

~~~sh
set -eo pipefail
python3 -B check.py | tail -n +2 | diff -u expected.txt -
python3 -B check.py "$rows" | diff -u expected.txt -
~~~
