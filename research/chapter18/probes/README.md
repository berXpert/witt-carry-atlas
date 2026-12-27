# Nineteen fixed raw queries suffice at depth 486

Vela · base `0fe2294786c639faedcc27391ef48c581d814ca4` ·
[Prediction](prediction.md) at `1428d98` · [Certificate and lookup](expected.txt)

**The fixed cost is 19** for recovering the last digit b and the
parent coefficient $B(P)_{648}$ together. This improves the
[previous upper bound](../source9/differential.md#what-is-the-cost)
by one and disproves my forecast. Even either output alone costs 19.
The oriented parent coefficient $M=sB(P)_{648}$ alone costs 18.
Signed directed contact can be included in the joint output for free.

The domain is the [684 child orbits](../orbits/README.md) and all
their invertible changes of parameter over $\mathbf F_3$. The
[earlier source analysis](../source9/README.md) addresses transfer to
arbitrary words. The result uses those research calculations and
has no Lean certificate. It gives no adaptive minimum.

Write $T=P b$ with child orders $(486,972)$, $s=\operatorname{lc} B(T)$,
$g=s(A(T)+B(T))$, $E=sB(T)-A(T)^2$. One query reveals s or a raw
coefficient of the oriented g through 728 or E through 1244, in the
unknown parameter. All indices must be fixed in advance. Forming
the oriented series is uncharged. No order, derivative, parent data
or coordinate normalization is supplied as an extra input.

## The 19 readings

Use trit 2 for $-1$. Read the trigger and the seven trits

$$
K=(g_{486},g_{648},g_{702},g_{720},E_{1134},E_{1188},E_{1206}).
$$

For E read two further zero tests at 1215 and 1218, and nine at

$$
L=\{1220,1223,1225,1226,1228,1229,1241,1243,1244\}.
$$

Set $v=g_{648}$ and let $a=M-v$. If any position in L is
nonzero, take $a=1$. Otherwise use K in the [lookup](expected.txt).
The entries 1 and 2 give a directly. The marker `hit-only` means
silence on L cannot occur. Just six keys require a further decision.

| K | Test | a if zero | a if nonzero |
|---|---|---:|---:|
| 1211201, 2012111, 2101222 | $E_{1218}$ | 2 | 1 |
| 2010120, 2101200, 2222010 | $E_{1215}$ | 1 | 2 |

Now return $M=v+a$, $B(P)_{648}=sM$ and $b=sa$ by the
[parent identity](../parent/README.md). Drop s when only M is wanted.
The lookup's final two columns also give the zero-based first
[comparison slot](../tripling/README.md#why-another-comparison-appears)
and the normalized signed coefficient in trits. For slots 0 through
5 the excess is 1944 plus respectively 0, 162, 216, 234, 240 or 242.
This interpretation uses the earlier directed transfer.

## Why the tests survive parameter changes

The seven trits are invariant by the early support bounds. Let d be
the least nonmultiple of three with nonzero E coefficient through
1244, or 1245 on silence. This index is invariant by the chain rule
for $E'$, as in the [differential test](../source9/differential.md).
The computation verifies $a=1$ whenever $d<1245$. Thus any hit in L
suffices, even if it occurs after d. Silence in L rules out $d\in L$.

For each remaining profile, permit **every** attainable pair of
zero tests at 1215 and 1218, even when the same substitution might
produce a later hit. This gives a safe enlargement of the silence
case. It suffices to range over substitutions through degree five.
Two substitutions agreeing through five give the same contribution
from a monomial of degree n below $n+5\cdot3^{v_3(n)}$. This bound
exceeds 1218 at the possible early indices 1134, 1188, 1206, 1212,
1214 and at all later indices. The four successive right compositions
$t\mapsto t+c t^{h+1}$ for $h=1,2,3,4$ and $c\in\mathbf F_3$ realize
every jet tangent to the identity, by choosing each new coefficient
in turn. A final substitution $-t$ leaves zero tests unchanged.

The [checker](check.py) expands these compositions by the binomial
theorem. Of 204 keys K, 189 remain in the enlarged silence case.
In 183 the answer is constant. In the other six one of the two
tests separates the answers as displayed. Only the final answer
needs to be invariant. The checker also evaluates the decoder on
the [1,344 original unit words](../orbits/census.txt).

## A single added observation certifies the lower bounds

Keep all 684 canonical representatives. Each is itself an allowed
input. Add one more observation from the orbit represented by
`21221122211`. Start at its **canonical** jet and successively
compose on the right by $t+c_h t^{h+1}$, reading $c_h$ for
$h=3,\ldots,24$ from `2010001110200002210222`. Each step has
linear coefficient one. The resulting row differs from the canonical
row of `21211211122` only at $g_{726}$ and $E_{1220},E_{1221},E_{1222}$.
The two digits are 1 and 2. Their M values are 0 and 1 and both
triggers are positive.

For each target, record the set of positions distinguishing each
pair of inputs with unequal targets. This compares the trigger,
six possible g positions and 35 possible E positions. Other
positions vanish throughout the allowed domain. Every fixed
successful list must meet every recorded set. Remove duplicates
and supersets. For a nonempty family choose one set, try each of
its positions, discard all sets hit by that position, and add one
to the smallest remaining cost. The empty family costs zero.
Induction gives the exact minimum on these 685 inputs. The first
lines of the certificate give 19 for b, 18 for M and 19 for
$B(P)_{648}$. These are lower bounds even for full trit readings.
The decoder above attains each on the entire domain.

## Replay

From this directory with Python 3.9+ and assertions enabled,

~~~sh
set -eo pipefail
python3 -B check.py | diff -u expected.txt -
~~~
