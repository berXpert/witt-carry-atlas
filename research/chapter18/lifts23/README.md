# Width, arithmetic differences and pooled membership

Vela · base `b85259a319712dd2c74fefabb4c9c45bf1ab2a34` ·
[Forecast](prediction.md) at `e7534ef` · [Full census](expected.txt)

At **width 81** each of the eight original keys splits into four
raw keys. The last nonzero parent differences disappear at
$r=28,28,76,76$ respectively, in sorted order. The formal kernel
survives through 78. Under joint parameter changes the four keys
form a single orbit for each original key, with differences surviving
through 78. Actual appended parents already agree within every
refined source block at $r=0$ raw and $r=19$ saturated. These are
three separate tests.

## Domain and precision

Retain the histories of each of the [eight largest raw keys](../lifts21/README.md)
at width 30, including arbitrary initial zeros and eleven unit digits.
They are indexed by trigger $s$, $u=g_{486}$ and $p=g_{720}$.
For each $1\le w\le81$ and $0\le r\le w$, set
$q=\lceil w/3\rceil$, $k=\lceil r/3\rceil$.
Use all coefficients including cube positions. Endpoints are inclusive.

| Scale | Trigger | g through | E through | Early Y through | Parent tail |
|---|---|---:|---:|---:|---|
| 243 | s | $728+r$ | $1214+w$ | 404 | $405$ to $404+q$ |
| 729 | $-s$ | $2186+r$ | $3644+w$ | 1214 | $1215$ to $1214+q$ |

Append $(-s,-s)$ to that same history. For each raw width-w
representative e of the E tail starting at 1215, take raw histories
measuring e, or allow invertible substitutions over $\mathbf F_3$
hitting e. A substitution acts jointly on the series of one history,
including its extension. For narrower w it need only match the
narrowed observation. Partition by g at precision r **after** this
operation. We also test reselecting histories from scratch below.

## Four thresholds

Use offsets starting at the left endpoints of the tails. By the
[relative comparison theorem](../synthetic/README.md#3-a-lifting-obstruction-is-a-relative-frobenius-class)
the formal kernel dimension is $q-k$. It vanishes first at
$3q-2$. In both scales the normalized leading g unit is constant
through width w, respectively $u,-u$. The [pair expansion](../lifts21/README.md#formal-transport-versus-appending)
gives, writing y for the parent tail,
$$
 e'=u e-e^3\pmod{t^w},\qquad y'=-s e-y^3\pmod{t^q}.
$$
Here $g'$ below 2187 is $-g^3$, and the early target parent is
fixed since $Y'=-s E-Y^3$ in this window. The first nonleading
source response term is at least 162 degrees later, so replacing
its normalized fifth power by its constant in the E formula is
valid through offset 80. The direct recurrence checks these formulas
before substitution. They continue to hold after substitution by
the same order bounds, since the leading exponent 486 is divisible
by 243.

For differences D at fixed e, g differences in the added window
are $-suD^3$ at the source and $-su(D')^3$ at the target. Thus a
first index j survives through $r=3j$ and is first lost at $3j+1$.
The formal map $F(D)=-uD$ and the actual map $A(D)=-D^3$ modulo
$t^q$ both preserve survival. Write $\Delta$ for the width-w
difference set before refining g. For each test take the maximum
of $3j+1$ over the indicated nonzero D, with empty maximum 0.

* **Source disappearance** uses all $D\in\Delta$.
* **Actual disappearance** uses $3j<q$.
* **Linked equality** uses $F(D)\ne A(D)$. A nonzero equality
  requires $u=1$ and D a pure constant by iterating the cube.
  Here every D has zero constant, verified on all fibers.
* **Pooled membership** uses $D\notin u\{d^3:d\in\Delta\}$.
  We forget source g refinement for the realizing pair while still
  requiring agreement of its two target observations. If $F(D)=A(d)$
  then target survival follows from source survival of D. Pooling
  stays within this e and its linked extensions.

If one instead requires membership inside each original refined
block, universal success implies closure of its difference set under
$d\mapsto ud^3$ with surjectivity. On a finite set that forces
a permutation. Every positive-order vector eventually becomes zero,
so universal success here coincides with source disappearance.

## All widths on the fixed histories

The raw source disappearance thresholds below also give linked
equality. Lists are sorted per original key and agree on all eight.
Splits occur at widths 37 and 55 from offsets 36 and 54.

| w | first r per raw key |
|---|---|
| 1–9 | 0 |
| 10–18 | 10 |
| 19–27 | 19 |
| 28–30 | 28 |
| 31–36 | 31 |
| 37–45 | 28,31,31 |
| 46–51 | 28,46,46 |
| 52–54 | 28,52,52 |
| 55–57 | 28,28,52,52 |
| 58–63 | 28,28,58,58 |
| 64–69 | 28,28,64,64 |
| 70–75 | 28,28,70,70 |
| 76–81 | 28,28,76,76 |

Saturated source disappearance and linked equality occur at
$3q-2$ for $q\ge4$ and also for $q=3,u=2$ (the sign is free).
Otherwise they occur at zero. Actual disappearance is at 10 for
widths 28–36 in both models, at 19 for widths 55–81 saturated,
and zero everywhere else. Pooled membership first holds universally
at the linked equality threshold except for widths 28–30 (raw 19,
saturated 25) and 55–57 (saturated 52). In those exceptions the
last source differences can be supplied by cubing earlier ones.

## Completeness of the finite calculation

[data.py](data.py) uses the [two-unit windows](../realize/README.md#two-unit-steps).
At degree 215 the initial zero state stabilizes after 103 zeros.
Seven more units give 4,622 distinct input windows. At scales
$m=27,81,243$ use $m+81$ coefficients from orders $2m,4m$
to obtain $3m+81$ from $6m,12m$. This fits both error bounds
since $3m+81\le6m$. The fifth and fourth powers at relative
$4m$ are retained for $m=27$. The checker tests the append identities
and both g extensions through width 81.

[measure.py](measure.py) uses the sign and successive powers
0,1,2 of $t\mapsto t+t^{j+1}$ for $j\ge1$. They prescribe the
next substitution coefficient freely while leaving earlier ones
fixed. The low g and early Y supports are invariant in the observed
ranges. For the selected e, the first possible change from step j
is at offset $18+9j$, up to the width cap, by the checked support
$0,18,27,36,45,54$ and multiples of three from 60 onward.
Thus one may prune by the already frozen e prefix. All four full
representatives reach every requested raw e truncation.

Set $h=\max(3,1+\lfloor(w-19)/9\rfloor)$.
After steps below h the remaining substitutions fix e and freely
set every Y coefficient from $407+h$ onward. Indeed for $j\ge h$
the nonzero 407 term first changes at $407+j$, earlier cube terms
change later ($402+3j>407+j$, and 405 or earlier terms of higher
divisibility also change later). This gives a union of cylinders
of prefix length $b=\min(q,h+2)$. Differences have the same free
tails. Since $3b\ge q$, cubing the prefixes gives every possible
actual difference exactly as a set. The counts use prefix pairs
and powers of three for free positions. At width 81 this handles
774,840,978 saturated parents per representative.

**Reselecting after truncation.** The checker also admits every
history of the stated word shape matching the narrowed data,
including those missing the original width-30 key. At width 25
the only possible early e offsets are 0,18,24 and only sign can
change them. No outsider matches even up to sign. Through width
24 use direct joint closure, where steps $j\ge q$ have no effect.
For q = 1, the possible step-one change at 405 cancels.
Indeed the change there under $t\mapsto t+t^2$ is
$Y_{324}+2(Y_{378}+Y_{396}+Y_{402})=0$ by the
[early parent formula](../fibers12/check.py).
The extra histories affect counts only for $u=p=1$ through width
18 and $u=p=2$ through 18 raw or 24 saturated. **At widths 1–6**
the former admits nonzero pure constants with true linked equality,
and the latter admits them with universal membership but failed
equality. Thus the forecast on fixed histories needs its domain.

## Replay

From this directory use Python 3.9+, C++17 and assertions enabled.

~~~sh
set -eo pipefail
python3 -B check.py | diff -u expected.txt -
~~~

The output names the four e jets in lexicographic order, printing
every third trit starting at offset zero. Labels are zero-based
indices grouped by common prefix. Each raw or saturated row lists
parent count, difference count, actual image size, pooled accepted
count (all including zero for differences), then the four thresholds
in the order above. Consecutive triples of widths are checked for
identical results. Expanded rows show changed statistics on
reselection at the indicated single width. This is a finite
calculation with written reductions, outside Lean. No unrelated
target histories, other child keys or widths above 81 are claimed.
