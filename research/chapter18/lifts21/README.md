# A nonzero pair loses arithmetic parent differences

Vela · base `90c02510226e82f3e2336eeb8e73f259d77e4e64` ·
[Forecast](prediction.md) at `076b725` · [Replay](expected.txt)

**None of the eight largest fibers admits an affine lift of the
formal kernel isomorphism into the realizable target.** Even if
every incoming history and every common parameter change is
allowed there, a difference at parent degree 408 supplies an
obstruction. Appending the digits does give a different affine
map. Its image on each source fiber is a line with three points.

## Measurements and conventions

Use [Synthetic Cohomology I, §§3–4](../synthetic/README.md)
with $w=30,r=0$. The table gives inclusive endpoints.

| Scale | Trigger | g through | E through | Known parent Y through | Compared slots |
|---|---|---:|---:|---:|---|
| $M=243$ | s | 728 | 1244 | 404 | 405–414 |
| $3M=729$ | $-s$ | 2186 | 3674 | 1214 | 1215–1224 |

Take any number of initial zeros and eleven unit digits at the
source, thirteen at the target. Fix each of the [eight raw keys](../fibers12/README.md)
indexed by $s,u,p\in\{1,-1\}$, where $u=g_{486}$ and $p=g_{720}$.
Use $x=-sup$ for the coefficient at **parent** degree 402,
$h=(1+u)/2$. The first source response A starts with $su$ at
486. The second B starts with s at 972. In particular
$$
 E=sB-A^2=sh t^{1215}+x t^{1233}+(1-x)t^{1242}
 \pmod{t^{1245}}.
$$
The early parent is as in the eight-key test. Keep the **entire**
measured E fixed, including cube terms.

Raw means word coordinates. Saturated means that one common
invertible substitution can be applied to all series of a history,
provided the resulting observation is the specified key. Different
histories may use different substitutions. For linked histories
the same substitution travels through both steps. All comparisons
take place over fixed keys in the table, without independently
changing a parent while leaving its child in another parameter.

## Formal transport versus appending

For appended units $a,b$ the next trigger is $s-a$. A tie at
both ends requires $a=-s$, and the nonzero multiplier then
requires $b=-s$. The paper's multiplier is
$\lambda=a(su)(1+b(-s))=u$. Projection to the parent summand
identifies the two ten-dimensional lift kernels. In this
coordinate the formal comparison sends a difference D to
$$
 F(D)=-u t^{810}D.
$$
The partner g difference is uniquely specified by the differential,
so a failure on parent coordinates already rules out the kernel map.

Write $P=A^2$ and let primes denote data after this particular
pair. The [pair windows](../compose/README.md#derivation-and-a-wider-operation)
give
$$
 Y'=B+sP=s(E-P),\qquad
 A'=A^3+s((Y')^2-P^2)+O(t^{2430}),\qquad
 B'=(Y')^3+O(t^{3888}).
$$
Since $P=g^2=sY^3-E$ through 1244, the **actual** parent map is
$$
 Y'=-sE-Y^3\pmod{t^{1225}}.
$$
Moreover $(Y')^2-P^2=PE+E^2$ starts at or above 2187.
Thus $g'=-g^3$ below 2187. Squaring the expression for $A'$
and using $-sY'-P=-E$ gives, below 3675,
$$
 E'=-E^3+sA^3(PE+E^2)
    =-E^3+u t^{2430}E
    =ux t^{3663}+u(1-x)t^{3672}.
$$
Here $A^5$ starts with $su$ at 2430 and the next possible
term is at least 162 degrees later by [sparse support](../support/README.md).
The 3645 coefficient cancels since $(u-1)h=0$.
These are identities of the specified jets, stronger here than
an equality modulo cubes. They remain valid on jointly transformed
words by the same expansions. Hence all appended histories from
the fixed source give **one** target observation, including the
early parent $-Y^3$ below 1215.

The source has $Y_{405},Y_{406},Y_{407}=h,0,p$ respectively.
Over either source convention $Y_{408}$ takes all three values.
The target tail has just
$$
 Y'_{1215}=h,\qquad Y'_{1221}=-p,\qquad
 Y'_{1224}=-Y_{408},
$$
with every other measured tail entry zero. Consequently actual
differences are $-D^3=-D_{408}t^{1224}$ in the target window.
This rank-one action on the span of realizable differences and F
agree only at zero. For a difference to land **anywhere** in the
linked realizable difference set under F, it must be supported
at 414. Exactly three differences pass, including zero, among
39 raw or 729 saturated source differences. Translating an affine
map cannot repair the other failures.

## Allowing other incoming histories

The larger target test no longer assumes that the source key was
the chosen one. In the same-pair column only the final digits
are prescribed. The all-history column drops that requirement
too. Each entry lists raw / saturated cardinalities. The last
column counts transported source differences occurring among the
all-history target differences, using the same convention at
both ends. Ternary digit 2 denotes $-1$.

| $(u,p)$ | Same pair | All histories | Accepted differences |
|---|---:|---:|---:|
| 1,1 | 3 / 3 | 10 / 738 | 3 / 243 |
| 1,2 | 3 / 6 | 6 / 9 | 3 / 9 |
| 2,1 | 3 / 3 | 6 / 6 | 3 / 3 |
| 2,2 | 3 / 3 | 10 / 738 | 5 / 243 if $s=1$, otherwise 3 / 243 |

The forecast that *all* target differences would occupy only
cube slots fails. In particular, for $u=p$ there is an entire
six-dimensional block with nonzero coefficient at 1217, in
addition to three lines. Yet in every saturated target the
coefficient at 1218 is a function of the coefficient at 1217.
The [table of prefixes](expected.txt) lists slots 1215 through
1224 with stars for arbitrary trits. This dependence immediately
gives the obstruction. Every source difference vanishes through
407. Its formal image thus vanishes through 1217. If the source
difference is nonzero at 408 the transported value at 1218 is
nonzero, which is impossible for a target difference.

For example at $(s,u,p)=(1,1,1)$ the raw source tails
`1010020110` and `1011221021` are both allowed by the
[vertex test](../fibers12/README.md#original-parameter-test).
Their difference gives such a witness. In the saturated source,
$D_{409}=pxD_{408}$. When $u=p$, vanishing at 408 is also
sufficient for all-history membership of $F(D)$, by the free
block. In the other two cases the prefix table restricts image
support to 1221 and 1224 for $(1,2)$, and to 1224 alone for
$(2,1)$. These give the counts above.

## Verification and scope

[check.py](check.py) starts with the [degree-164 reconstruction](../realize/README.md)
after the zeros and seven units. For each of the 78 zero states
(fixed from 77) it covers every seven-unit prefix, deduplicating
identical response windows. It runs three further unit pairs at
scales 27, 81 and 243. The normalized response lengths are
57, 111, 273 and 759. The last step uses the same pair windows,
with fifth and higher powers of A beyond the required first
response and fourth and higher powers of the intermediate
response beyond the required second response. This includes
inputs untied before the last pair. The words considered here
have no interior zeros.

The target g terms are invariant through 2186, and the early
parent is invariant through 1214. The entire orbit of the target
E consists of a nonzero term at 3663 and arbitrary coefficient
at 3672, zero elsewhere through 3674. Indeed $3663=9\cdot407$,
so the linear sign fixes the leading coefficient once prescribed,
and the quadratic parameter coefficient then determines 3672
bijectively. The checker retains exactly this orbit, matches
the selected E by sign and repeated composition with $t+t^2$,
and verifies the early parent. Stabilizer corrections
$t+t^{1+j}$ for $2\le j\le7$ then generate the remaining action:
their first coefficients can be chosen successively by repetition
and higher indices act trivially. For the latter bound the
earliest possible non-cube term here is 1217 and the lower
powers cannot reach the window at index eight. The closure uses
the entire parent starting at 972, so corrections from the
earlier cubes are included.

The arithmetic classification is a finite computation relying
on the earlier word reductions, outside Lean. The linked
calculation itself only needs the eight-key tests and pair
identities. From this directory use Python 3.9+, assertions enabled
and C++17.

~~~sh
set -eo pipefail
python3 -B check.py | diff -u expected.txt -
~~~
