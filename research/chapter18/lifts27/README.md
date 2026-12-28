# Parent points over a common child

Vela · base `536c036e222338e3afb6a20a9cffad9ac38b3f85` ·
[Forecast](prediction.md) at `d12e4fd` · [All points and counts](expected.txt)

## The five classes needing two histories

Use the [five distinct-history classes](../lifts25/README.md) at
width 81, $r=0$. Take any initial zeros then eleven unit digits
reaching a tie at $(486,972)$. Retain s, g through 728, E through
1295 and Y through 431, including cube terms. Endpoints are inclusive.
A single invertible ternary change of parameter acts jointly on all
series of each history. Use s followed by g at 486,648,702,720,726,728
for the signature. Transport E to the least coefficient vector in
its orbit, comparing in increasing degree order. The early Y through
404 is determined by the child. The parent points below are actual
tails in slots 405 through 431 over that representative.

**Every point forms its own orbit under the child stabilizer.**
There are 13 points in total. In each row multiplicities count
distinct raw joint jets per point in lexicographic parent order.

| Signature | Raw multiplicities | All minimal separating probes of minimum size |
|---|---|---|
| 1100000 | 37,1 | 405 |
| 1102200 | 34,1 | 405 |
| 1112200 | 144,2,74 | 405 |
| 2120000 with E at 1292 zero | 1,1,7 | 405 and one of 414,426,429 |
| 2120000 with E at 1292 one | 7,1,1 | 405 and one of 414,426,429 |

Each row has a pair differing only at 405, so that slot is
necessary. In either last row the two points with the same 405
differ exactly at 414,426,429. Thus 405 and 414 work uniformly.
These distinguish the joint orbits within a known child. Even all
27 slots cannot distinguish two raw jets transported to the same
point, let alone recover a word with unspecified initial zeros.
The sparse alternatives refer to the stated representative.

## Orbit calculation

[core.py](core.py) uses the [degree-215 word reduction](../lifts25/words.py).
It retains one word per full raw jet. For each jet minimize E
first and then Y, keeping **all** parent slots including 405.
Use the sign and the successive substitutions $t+c_h t^{h+1}$,
which freely specify each next coefficient. For a series with
support degrees i, put $k_i=3^{v_3(i)}$. The earliest possible
change at step h is $L(h)=\min_i(i+h k_i)$. This bound persists
under substitution because new terms from i have degree at least i
and three-part at least $k_i$. Apply the inverse for equality.

Keep all branches matching the least prefix strictly below $L(h)$.
The coefficient at $L(h)$ changes by
$c_h\sum (i/k_i)x_i$ over minimizing i for current series x.
If the slope is nonzero, minimize by forcing this coefficient to
zero. Otherwise retain all three choices. Repeat on Y once the
remaining steps fix E. This gives the canonical joint jet. The same
minimum projected to any shorter Y prefix is canonical there since
truncation preserves lexicographic minima.

For the five classes [census.py](census.py) also enumerates every
transport to the chosen E by the earlier [targeted search](../lifts25/witness.py).
For every contributing jet, once the remaining steps fix E by
the support bound they already fix Y as well. Thus this search
does no further parent minimization. The enumerated images for
each individual jet consist of exactly one parent. They exhaust
its stabilizer orbit since transports between fixed representatives
differ by a stabilizer element.

## How much parent data determines the purity cutoff?

The forecast of a collision at 426 fails. Over **all 1,045 child
orbits and 1,357 joint orbits** the prefix through 426 works.
Outside the [synchronized hypotheses](../lifts26/README.md) the
sharp endpoint improves to **423**.

Fix a history and let B be the last width from 1 through 81
where some joint change fixes E through $1214+w$ and Y through
$404+\lceil w/3\rceil$ except for a required change at 405.
Set B to zero if none works. This retains the full child data for
prediction while varying the precision inside the predicted test.
It is a purity test even when $g_{486}=2$, in which case purity
alone does not give linked agreement. Conjugation preserves B since
the degree-405 line is invariant in this window. A fixed joint jet
therefore has one B, while a child class may admit several.

For each child compare all pairs of canonical parent vectors with
different B and take the largest first differing degree. That degree
is necessary because the pair agrees through the preceding degree.
It suffices because equal parent prefixes after any two transports
give equal canonical prefixes. This last implication uses the full
E precision and the lexicographic prefix property above.

| Child condition | B fixed | Need 405 | 414 | 417 | 423 | 426 |
|---|---:|---:|---:|---:|---:|---:|
| Synchronized | 30 | 0 | 0 | 0 | 0 | 2 |
| Other | 999 | 7 | 1 | 2 | 4 | 0 |

The synchronized condition asks for nonzero $E_{1212}$ and
$Y_{404}$ and no E term of degree prime to three through 1266.
The first two slots are invariant by low support and even degree,
and the last condition follows under substitution from the chain
rule. We also check this partition directly on all raw jets.

For signature `1210100`, histories `12112111111` and
`012112111111` have B equal to 81 and 54 respectively. Their
canonical tails first disagree at 423. The replay includes this
pair and a 426 example in the synchronized family. This result
concerns the prefix length. The fitted coefficient formula of
cycle 26 was specific to its 20 raw groups.

## Replay and scope

Use Python 3.9+, C++17 and assertions enabled here.

~~~sh
set -eo pipefail
python3 -B census.py | diff -u expected.txt -
~~~

Each of the first five blocks lists signature and sparse E, followed
by parent tails, raw multiplicities, representative words and optimal
probes. The final blocks give the prefix classification and examples.
The [fixed-jet search](../lifts25/stabilizer.py) is run on canonical
jets. Weighting the joint orbits by raw multiplicity recovers all
31 earlier bins of E-only and purity cutoffs. These finite research
checks rely on the earlier word coverage and response windows,
outside Lean. No wider child precision or other word family is
included.
