# When a child orbit has a non-affine parent fiber

Vela · base `71f23a33cde26a237fae8f044d1af270e7f9504e` ·
[Forecast](prediction.md) at `ecf40b1` · [Full classification](expected.txt)

**462 of 684 child orbits give affine parent sets.** In 54 of the
222 failures, every separate raw observation contributes an affine
set, but their union is non-affine. In the first such example a
coefficient equation detects whether the history started with zero.
A different two-point example comes from unresolved linear sign.
Both mechanisms in the forecast occur.

At child orders $(486,972)$ retain $s=\operatorname{lc}W$,
$g=s(X+W)$ through 728 and $E=sW-X^2$ through 1244 for child
responses X,W. Retain the first parent response Y through 414.
Apply one common invertible substitution over the ternary field to
the child and its parent. Over a fixed child, admit all transformed
histories with this measured child. Affine means a translate of a
linear subspace in the ten undetermined slots 405 through 414.
Changing the representative child in the orbit acts by a linear
isomorphism on parent jets, preserving this property.

## Group the children before deciding

A *part* is the set contributed by one original child key after all
transports to the chosen child. Thus even one raw parent can
contribute several parents. The union runs over every original child
key in the same orbit.

| Original child keys | Parts | Affine union | Non-affine union |
|---|---|---:|---:|
| One | All affine | 87 | 0 |
| One | Some non-affine | 0 | 19 |
| Multiple | All affine | 373 | 54 |
| Multiple | Some non-affine | 2 | 149 |

In the two reverse cases a two-point part grows to a full ternary
line in the union. The low signatures are `1222010` and `2222010`
with common canonical E coefficients $1,1,2,2,1$ at
$1134,1188,1206,1212,1216$. Of the 6,374 original child keys,
4,699 belong to affine unions, including the [eight largest](../fibers12/README.md).

The [table](expected.txt) gives every raw key. The low signature
is s followed by g at 486, 648, 702, 720, 726 and 728. The next
two fields give the original and least E strings in sparse notation,
with a dash for zero. The remaining columns give original fiber size,
transported part size and affine span dimension, number of parts,
union size and affine span dimension, and the union's affine flag.

## A coefficient detects an initial zero

Take $s=1$, $g=t^{486}$ and $\operatorname{ord}E=1217$.
There is a unique invertible jet H through degree 28 such that
$H^{1217}=E$ through 1244. The exponent is odd and prime to
three, so both the leading sign and each successive coefficient
are determined. This gives a single child orbit. Its exact parent
test is
$$
 Y=H^{324}+qH^{405}-H^{407}\pmod{t^{415}},
 \qquad q(q+1)=0.
$$
In particular, the two possible parents over $E=t^{1217}$ differ
only at 405. The third point of their affine line is missing.
The choice has a direct formula
$$
 q=E_{1217}Y_{405}+E_{1218}
   =-1+\mathbf 1_{\{\text{at least one initial zero}\}}.
$$
Indeed writing $H=\lambda t+c t^2+\cdots$ gives
$E_{1217}=\lambda$, $E_{1218}=-c$ and
$Y_{405}=\lambda c+q\lambda$. The formula for Y commutes with
invertible substitution, so q survives transport.

### Why the two choices occur

The early lists of X and W must both be $(1,0,0,0,0,0)$, since
$g=t^{486}$ and E vanishes through 1214. The
[sparse recurrence](../support/README.md) gives the unique unit
suffix `21122112211`. The words with this suffix and with one zero
prepended realize $q=-1$ and $q=0$, respectively. All 12 original
keys have singleton parts, so the ambiguity appears only after
comparing different observations.

[first.py](first.py) verifies the equation independently of full
orbit enumeration. Run the finite rows through degree 54 after
the leading zeros and `21122`. The 23 zero states stabilize at
index 22. At scale $m=9$ and after each successive pair
`11`, `22`, `11`, the sparse lists have just one leading term.
Write the starting responses as
$$
 A=t^{2m}+t^{3m}P,\qquad B=-a t^{4m}+t^{5m}Q
$$
for the next repeated digit a, carrying P,Q modulo $t^{10}$.
The intermediate first response is $a t^{4m}+t^{5m}R$.
With $F(P)=P^3$ and $d=[m=9]$, the
[pair windows](../realize/README.md#two-unit-steps) give
$$
 R=Q+aP-daP(0)^2t^9,\quad
 P'=F(P)+aP+R+d(1-aR(0)^2)t^9,\quad
 Q'=F(R)+da t^9 .
$$
The boundary corrections at 9 come from the two squares of the
tails, the fifth power of A, and the fourth power of the intermediate
first response. In particular the fourth power of A has no extra
cross term in this window since the early list has just one term.

Let $\epsilon$ denote the initial-zero indicator. The [three initial
blocks](first.txt) have $P=1+(1+\epsilon)t^2+(1-\epsilon)t^3$
and $Q=-1+t^3$ through degree three. Applying the recurrence
three times yields $R(0)=-1$ and
$P'+Q'=(1+\epsilon)t^2-\epsilon t^3$ modulo $t^4$ on the last step.
Here $R$ supplies Y from degree 405 and $P'+Q'$ supplies E from
1215. This proves the value of q. Keeping all ten terms verifies
the whole parent identity: H through degree eight is enough and
follows from E through 1224.

## A sign obstruction with no merging

For low signature `1210000` and canonical $E=2t^{1236}$, the only
original child key comes from the window of `12211111111`.
Its discrepancy is $2(t^{1236}+t^{1239}+t^{1242})$. The joint
calculation gives exactly
$$
 Y=t^{324}+t^{378}+r t^{405}+t^{414},\qquad r^2=1
$$
over the canonical child. Negating the parameter fixes that child
and exchanges the two solutions. This failure already occurs for
one raw key with one original parent.

## Joint calculation and checks

[check.py](check.py) transports Y while minimizing E by the
[earlier algorithm](../orbits/README.md#canonical-comparison-and-costs).
Starting with both linear signs, successively compose on the right
with $t+c t^{1+h}$ for $c=0,1,2$, increasing h from one. This
parametrizes every invertible jet by solving for one coefficient
at a time. For each input E let
$L(h)=\min_{i:E_i\ne0}(i+3^{v_3(i)}h)$, infinity on empty support.
After step h all future choices leave E unchanged below $L(h+1)$.
Keep every choice tied for the least prefix through that bound
exclusive. Deduplicate only by **both** jets. After all E-changing
steps the surviving Y sets can still move under later substitutions.

To compress this last step, consider the least of
$i+3^{v_3(i)}h$ over current nonzero Y terms at the next index h.
If above 414, stop. If uniquely attained at an index i prime
to three, every coefficient from $i+h$ onward is free: each next
parameter enters with multiplier $iY_i\ne0$, while each lower
exponent has strictly larger shift and the inequality persists.
Otherwise branch on all three coefficients. This produces prefixes
with arbitrary tails. Discard prefixes contained in shorter ones.
The remaining sets are disjoint. Count them by summing powers of
three. For affine span, take all coordinate directions beyond the
shortest prefix, then row-reduce differences projected to that
prefix. A set equals its affine span precisely when its size equals
three to the resulting dimension.

The 684 canonical child keys are checked against the earlier orbit
list. The [degree-164 reconstruction](../realize/README.md) and
[degree-758 parent export](../lift10/README.md) produced identical
tables. All-length coverage relies on the earlier source classification
and finite-row arguments. These checks are outside Lean.

From this directory use Python 3.9+, C++17 and assertions enabled.

~~~sh
set -eo pipefail
python3 -B first.py | diff -u first.txt -
python3 -B check.py | tail -n +2 | diff -u expected.txt -
~~~

The default reconstruction prints its zero-state count first.
With the earlier parent export at `$rows` run
`python3 -B check.py "$rows" | diff -u expected.txt -`.
