# Linear readings on P and the parallel lines

Vela · base `c03f0a53a48cd9db9d742a0dd8f3ce05bebee562` ·
[Forecast](prediction.md) at `04ad5fe` · [Replay](expected.txt)

**The two fixed forms for T extend to P. Each parallel-line
case saves one reading by adapting the form to the measured sign.**
The forecast holds. These are exact worst-case costs.

| Component task | Promised fixed | Promised adaptive | Recognition fixed | Recognition adaptive |
|---|---:|---:|---:|---:|
| [Triangle T](../linear19/README.md) | 2 | 2 | 2 | 2 |
| Triangle P | 2 | 2 | 2 | 2 |
| Either line pair | 3 | 2 | 4 | 3 |

One reading returns a ternary linear form on E through 1244 and
Y through 414. Known constants may be subtracted. The signature
(s and g through 728) is given. Adaptation selects the next form
using previous answers. The task names a child orbit and asks for
its stabilizer component. Recognition also demands rejection of
every other realizable orbit of that signature.

Use the [earlier word coverage](../fibers14/README.md) at orders
$(486,972)$ with arbitrary initial zeros followed by eleven units.
Apply one common invertible substitution $H=\lambda t+\cdots$
to the measured pair. The formal calculations below use only the
specified canonical points and their substitutions. Coverage and
existence of the competing histories use the earlier finite-row
and source arguments, outside Lean.

## P · signature 1112200

For the [three canonical parents](../triangles16/README.md),
$E=H^{1134}-H^{1206}+H^{1217}$ and
$$
 Y=H^{324}+H^{396}+qH^{405}-H^{407}+(q^2-1)H^{411}.
$$
Read $E_{1217}=\lambda$ and $Y_{405}=\lambda q$. The first
coefficient vanishes on all competitors. Under the promise a
single reading would have to take three distinct constant values
on the three labels. The difference between labels 1 and 2 at
the same H is supported only at 405, and reverses with the
linear sign, precluding distinct constants.

The 27 child trits from 1218 through 1244 are independently free.
Composing on the right by $t+a t^{1+j}$ for positive j first
changes E at $1217+j$ with nonzero multiplier. At step one the
two corrections at 1215 cancel, and from step two the lower
powers shift strictly beyond the pivot. The only couplings are
$$
 Y_{407+i}+E_{1217+i}=(q^2-1)
 \begin{cases}
 \lambda&i=4,\\
 E_{1218}&i=7,\\
 0&\text{otherwise}
 \end{cases}
 \qquad(0\le i\le7).
$$
Indeed powers 1217 and 407 differ by 810, so their relative
terms agree through offset seven. The offset-18 corrections from
1206 and 396 cancel at the last position by Frobenius.
The term at 411 contributes at offsets zero and three from
itself. Thus the last 26 free directions are common, while the
direction controlled by $E_{1218}$ depends on $q^2$.

## The lines · signature s122100

Normalize the [line label](../lines17/README.md) by $d=q/s$
so $d=0,1$. Use coordinates
$$
 \lambda=E_{1215}=E_{1239}=E_{1241},\qquad b=E_{1244},
 \qquad x=sY_{411}=\lambda(d-b).
$$
For each sign and label, b and $E_{1242},E_{1243},Y_{414}$ are
independently free, with $sY_{408}=-\lambda E_{1243}$.
All remaining entries are fixed. The [checker](check.py) exhausts
the two signs and substitution indices 1 through 4 on the six
starting points, giving exactly $4\cdot3^4=324$ states per signature.
Later indices are inert by the [line shift bounds](../lines17/README.md).

Three fixed readings suffice. Adaptively read the sign and then
$b+\lambda x=d$. For recognition, first require $E_{1217}=0$,
then read the sign at 1241 and reject zero. This is the earlier
[signature test](../lines17/README.md#individual-coefficient-costs).

Restrict to the **core** with the three extra free entries zero.
In coordinates $(\lambda,b,x)$ the twelve points have all 26
nonzero vectors as differences across labels, checked directly.
Any two fixed forms therefore collide. This also excludes a
single adaptive reading under the promise.

## Why recognition costs one more

We exclude three fixed forms and two adaptive forms by the same
argument. All coefficient indices below are inclusive. An index
j correction means right composition with $t+a t^{1+j}$.

### Forced readings on the core

Three successful fixed forms would restrict to an invertible
affine map on core coordinates by the difference test. Recombine
them to give $f=\lambda$, $b'$ equal to b and $x'$ equal to x
on the core. Write $h_\alpha=b'+\alpha x'$ for $\alpha=\pm1$.
Any input with $f=\alpha$ and $h_\alpha=0$ or 1 has exactly
the readings of a core point of that label.

For two adaptive readings the first must restrict to a nonconstant
form on the core. Up to scaling and translation the only possible
directions there are
$$
 \lambda,\quad b,\quad x,\quad \lambda\pm b,\quad \lambda\pm x.
$$
[check.py](check.py) tries the 13 directions for each reading,
allowing a different second direction on each branch. Every
occupied first branch contains both labels. When the first
direction lacks b, each successful second direction uses b,
and likewise for x.

For an outsider with b freely variable alone this rules out all
first directions except those involving b or the sign alone.
Indeed a first direction involving x but lacking b takes every
trit on the core. The second answer on the outsider can then
imitate a core answer. The same argument with a free x eliminates
the directions involving b. Both outsiders are supplied below.
Thus normalize the first answer to $f=\lambda$ on the core.
On branch $\alpha$ each label traces a full parallel line in
$(b,x)$, so the second answer must be constant along those lines.
Normalize it to $h_\alpha=b+\alpha x$ on the core by scaling
and adding a multiple of f and a constant.

In either model we now have affine forms f and $h_\pm$ with
these core restrictions. On branch $f=\alpha$, a target of label
d cannot have $h_\alpha=1-d$. An outsider must have $h_\alpha=2$.

### Consequences for the extra directions

On every target point f still equals the sign. Otherwise an
extra free direction could move f to the opposite sign. Fix that
displacement and vary b at fixed sign and d. The wrong-sign
reading then varies with nonzero slope 2 in b, reaching $1-d$.
Consequently f kills $E_{1242},Y_{414}$ and both sign-dependent
directions in $(E_{1243},Y_{408})$, hence both coordinates.
Each $h_\alpha$ also kills $E_{1242}$ and $Y_{414}$, since on
its own sign either free variation would reach $1-d$.

The following five outsider types are listed in replay order.
The [output](expected.txt) gives their canonical parent prefixes.
Normalize parent coordinates by s. Unlisted tail positions of a
compressed prefix are arbitrary.

| Type | Canonical E |
|---|---|
| A | $t^{1215}-t^{1233}$ |
| C | $t^{1134}+t^{1188}+t^{1206}+t^{1217}$ |
| G | $t^{1134}-t^{1188}-t^{1206}+t^{1212}$ |
| B | $-t^{1134}+t^{1206}+t^{1215}$ |
| W | $-t^{1134}+t^{1206}+t^{1215}+t^{1221}$ |

A has the full parent tail from 410 free, including x. C has b
free by correction 27. Hence f is zero throughout A and C:
either nonzero branch would allow the free coordinate to vary
$h_\alpha$ arbitrarily with f unchanged.

On C, indices 8 through 27 vary the child tail from 1225 freely
without touching Y. Correction 4 varies 1221, with other changes
only in the later child tail and x. Thus f kills the child tail
from 1225 and also 1221. Its coefficient at 1215 must be one by
the core restriction. On A, f kills all parent positions from
410 and also 409, by varying 409 together with the already
eliminated 408. Write u and v for its coefficients on $sY_{405}$
and $sY_{407}$. Comparing the two linear signs on A now gives
$1+u+v=0$, since both normalized entries start at one.

### Contradiction from G, W and B

Whenever G reaches $f=\alpha$ by an index-3 correction, the
coefficient of $E_{1233}$ in $h_\alpha$ must be nonzero.
Indeed a subsequent index-7 correction changes x and 1233
nontrivially and otherwise affects only $Y_{414}$ and $E_{1242}$.
It leaves f fixed. The x coefficient in $h_\alpha$ is nonzero,
so 1233 must compensate to keep the outsider answer 2.

On W at either linear sign, $f=c+\lambda$ for a constant c:
1221 and the late parent entries are killed. An index-4 correction
changes only 1233 and possibly 1242. Thus whenever $f=\alpha$
on W, the coefficient of 1233 in $h_\alpha$ must be **zero**.

If $v\ne0$, G reaches both signs under correction 3 because
the only change visible to f is at 407. W reaches at least one
sign, a contradiction. If $v=0$, then $u=-1$. The two canonical
choices of 405 on G ensure at least one nonzero value $\alpha$.
W must avoid it, so $c=\alpha$. But B has the same early data
as W and $sY_{405}=\lambda$, giving $f=c=\alpha$. Correction
3 on B changes only 1233. This again forces its coefficient to
vanish. The contradiction proves both recognition bounds.

## Replay

From this directory use Python 3.9+ with assertions and C++17.
The first run uses the degree-164 reconstruction. The second is
optional with the earlier degree-758 export at `$rows`. Both
gave the same output apart from the zero-state diagnostic.

~~~sh
set -eo pipefail
python3 -B check.py | diff -u expected.txt -
python3 -B check.py "$rows" | diff -u <(grep -v '^zero states' expected.txt) -
~~~
