# D9 · Fixed readings and common-parameter precision

[Forecast](prediction.md) · [D8](../orbit8/README.md) · [Replay](replay.sh) · [Transcript](expected.txt)

Base `4a3ef22d95360e1f5dc652f12b6bd0bc33feb470`,
`codex/vela-18-dual9`. Research arguments with finite checks.

Use the four thirteen-unit suffixes w and arbitrary initial zero
counts z of [D8](../orbit8/README.md#what-is-predicted), in the
same order. Given the D6 parent orbit, predict the full fifteen-unit
child orbit or nontie for **any** supplied unit pair. Within each
given parent the answer is equivalent to knowing $(w,q_{256}(z))$
by D7. This is a different question from [K8 strict contact](../../contact-class/k8/README.md),
where the four suffixes give four futures and z does not split them.

## One map across all parents

Read E in the original word parameter, after removing cube slots,
below relative cut 1305 from degree 2916. All measurements in
this table are fixed across the four suffixes and all parent orbits.
The decoder can use the given orbit. Support counts the union of
the coefficient positions used by the readings.

| Measurement model | Parent labeled | Labels withheld |
|---|---:|---:|
| Individual coefficients | 9 | 9 |
| Linear forms using at most nine positions altogether | 8 | 9 |
| Linear forms on the whole prefix | 5–6 | 6 |

The five-form forecast in the labeled case remains open. D8's five
forms depend on w. The six forms here work even without labels.
Thus a five-form solution must use at least ten positions. Another
necessary condition comes from z = 14 through 257 within each w.
There are 244 inputs and only 243 codes. The kernel must contain
the difference for 251 and 252 or for 254 and 255 in each suffix.
These are the only pairs here with the same required answer.

### Reading the six-form certificate

[six.txt](six.txt) has one integer for each offset 0 through 1304.
Use its six base-three digits, low first, as one column of the
measurement matrix. Apply it over the ternary field. Form a key
from the six results and the [D6 class](../orbit6/README.md#inputs-and-classification).
With labels withheld the class uses the smaller complementary
suffix index once $q_{12}\ge3$. [fixed.py](fixed.py) verifies
the lookup against all 3,872 histories and obtains 1,032 distinct
keys. The certificate has support 249. No optimality of this
support is assumed.

To find it, subtract the z = 257 row within each suffix. Work
backward through z = 256 to 14, assigning six weights at the first
changing slot. Reject choices colliding with assigned codes in
either complementary pair. Reserve distinct base codes for opposite
signs. Then separate the small mergers and adjust low columns to
restore the reserved translations. The saved weights suffice to
verify the result independently of this search. Requiring codes
to be distinct even for both allowed mergers would rule out five
trits by construction, so this greedy test cannot decide that case.

### Exact fixed supports

At this cut all rows from z = 257 onward equal the last one in
their suffix. Form every pair of rows with equal given parent and
unequal required answer among the 258 representatives per suffix.
This gives 118,588 labeled comparisons and 237,694 without labels.
A support works exactly when it intersects every difference.
Choose a remaining comparison and branch over its nonzero slots.
After choosing a slot discard all comparisons it resolves. For
the final slot intersect candidates with any still missed comparison
until a candidate works or none remain. This exhausts the supports
and counts each sorted set only once.

No set of eight works. There are 4,429 labeled solutions of size
nine, including
$$(901,1265,1280,1288,1294,1298,1300,1303,1304).$$
Exactly 17 work without labels, including
$$(1003,1268,1285,1286,1298,1300,1301,1303,1304).$$

For each labeled solution, [directions.cpp](directions.cpp)
restricts comparisons to z at least 14 and checks which of the
9,841 projective directions occur. For 3,880 supports all occur.
At most 165 are missing on any support. None of the missing sets
contains a plane of vector dimension two. Indeed for independent
missing vectors u,v the directions of $u+v$ and $u-v$ would both
have to be missing. A kernel of dimension at least two is therefore
impossible. On the first displayed support the line spanned by
$(1,1,1,0,1,0,0,0,0)$ avoids **all** required differences.
[Eight readings](smallsupport.py) subtract the first coordinate
times that vector and retain coordinates two through nine. For
the 17 solutions without labels the full comparison set contains
every direction, so the kernel must be zero.

## How much more of the raw parent is needed?

Now give the labeled parent and an **independent joint orbit**
of A and B in one common parameter allowing either orientation.
The original parameter is unavailable. Write $A=t^{1458}a$ and
$B=t^{2916}b$. Keep 1458 terms of a as in D8. The least length
of b that suffices for prediction is

| Joint observation | Relative B cut | Absolute B cut | Increase over D8 |
|---|---:|---:|---:|
| Raw A,B | 1942 | 4858 | 484 |
| Both modulo cubes | 1943 | 4859 | 485 |

The separating raw coefficient has relative degree 1941, divisible
by three. The projected test needs the next degree. These bounds
concern the specified windows with a fixed A cut.

### Arithmetic and projected comparison

Use the [complete D6 state](../orbit6/README.md#finite-reduction-and-reproducibility)
through degree 1943 inclusive. At 967 zeros the full zero state
is fixed. As in [D7](../review7/README.md#why-the-parent-data-suffice-for-the-finite-calculation),
let C,G denote the 972 stripped terms at eleven units. For the
last digits m,n set $y=G-mC^2$. Below relative cut 1944 use
$$
 b=y^3+n t^{972}y^4+x t^{1458}.
$$
Here x is the first sign. D7 discards the last term on projection.
To retain it apply the [even auxiliary formula](../../delay15/README.md#uniform-auxiliary-window)
at $d=486$. The correction is the 27th power of the nine-unit
first response. It starts at $27\cdot162=4374$ with coefficient
x. The next term is at least $27\cdot54$ degrees later by the
gap. The remaining error starts at $10d=4860$. Sixteen direct
integer-ghost comparisons through degree 4859 check both raw rows
at z = 0,1,8,15. The standard pair formula gives a below 1458.

The first noncube offsets are 782 and 1268. At absolute degrees
2240 and 4184 apply [D5 normalization and elimination](../orbit5/README.md#4-an-exact-stabilizer-calculation).
Both heads are even, so orient the first nonzero odd canonical
coefficient to one. [pair.py](pair.py) computes 676 normalized
terms and [invariant.py](invariant.py) restricts the canonical
prefix. At B cut 1943 the prefix of length 675 together with the
given parent determines the answer. At 1942 the only conflicting
groups within each suffix are z = 248,249 and z = 256 through
967. The latter group has only two required answers, according
as z equals 256 or exceeds it. This verifies both projected bounds.
Raw equality implies projected equality, so these are also the
only remaining comparisons for the raw upper bound.

### Why the cube slot resolves the last ties

On both groups the odd canonical coefficient at index 135 is 2
before orientation. Reversal cannot match them. For a tangent
change $t(1+u)$ let d be the first positive degree of u. A
monomial of degree j first moves by $3^{v_3(j)}d$ degrees.
In A the earliest possible changed degree is the minimum of
$$
 1458+729d,\quad 2106+81d,\quad 2178+9d,\quad 2240+d.
$$
The checker verifies the low support. Any additional exponent
between 2178 and 2240 is divisible by nine. For d = 2 through 7 the third term wins, then the fourth wins.
At d = 1 three terms tie at 2187, so this argument alone would
leave a possible alignment. [early.py](early.py) checks both
nonzero first coefficients and extends surviving prefixes one
trit at a time through degree seven in u. With t-index k the
first unknown, compare a below the minimum of the displayed
bounds at k, subtracting 1458. Every later correction begins at
or above that cut. The test computes the actual substituted
powers by Frobenius and repeated squaring. No nonzero first
coefficient survives through relative cut 790 on any relevant
prefix. Thus every earlier move is visible.

Compare z = 248 with 249 using $d_0=506$, and z = 256 with
each larger representative using $d_0=522$. The raw rows agree
below offsets $782+d_0,1268+d_0$ respectively. Thus a match
requires u of order at least $d_0$. At this depth the earlier
cube terms stay fixed through both windows. In b the first
positive offset is 486 and $486+3d_0>1944$. The constant
monomial has absolute degree 2916 and also stays fixed.
Quadratic terms on the noncube tails are outside these windows.

Write $J_a$ for the coefficient sequence of A multiplied by its
absolute degrees starting at 2240, and $J_b$ analogously at 4184.
Let $D_a,D_b$ be the two row differences starting at offsets
$782+d_0,1268+d_0$. Matching A forces $u/t^{d_0}=D_a/J_a$
to the available precision, since $J_a$ is a unit. It is possible
to match both precisely until the first discrepancy in
$$
 D_aJ_b-D_bJ_a.
$$
The available widths agree at B cut 1944. In both comparisons
the first discrepancy index is 151, giving B degrees 1925 and
1941 respectively. This proves sufficiency at 1942 and gives an
actual common alignment below 1941 exclusive for the last pair.
The lower example also matches the original D8 projections in
that same parameter since the original raw windows suffice to
compute them.

## Replay

From the repository root with C++17, GMP, pkg-config, Python 3
and NumPy run

~~~sh
bash research/chapter18/duality/orbit9/replay.sh
~~~

The [driver](verify9.py) rebuilds the complete sample, checks
[direct ghosts](direct.py), tests the linear certificate, enumerates
supports and compares joint orbits. These are research arguments
with finite checks. Neither the normalization theorem alone nor
the finite calculations establish a general word decoder.
