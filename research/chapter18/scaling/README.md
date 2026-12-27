# A shared decoder at depths 54 and 162

Base `a4e410d9f16498f7df819639036f8dcb15ce10c4` ·
[Prediction](prediction.md) at `58969ac` · [Results and signed lookup](results.txt)

**One rule works at both scales.** Let T have orders $(54k,108k)$,
$k=1$ or $3$. Use $s=\operatorname{lc} B$, $g=s(A+B)$ and
$E=sB-A^2$. The trigger s is a trit, with 2 denoting $-1$.
Append `0211022` when positive or `0122011` when negative, then
0011 or 0022. The output is $J/k$ and the matching residual
coefficient divided by the final leading sign of B. The final first
order is $10206k$, so this also determines $J/d$.

After reading the positions at scale k, the lookup does not need k.
The following five values suffice for the signed output.

$$
g_{54k},\quad g_{72k},\quad g_{80k},\quad E_{126k},\quad E_{132k}.
$$

Among the common coordinates below, this is the unique smallest
fixed set, even for the order alone. Four queries suffice adaptively
and three cannot. The cost counts readings of already oriented
series. The lower-scale four from cycle six omitted the last two
new positions $80k$ and $132k$ and included $78k$ instead.

## What survives the change of scale?

Compare words with the same trigger. The original four positions
at depth 54 and their triples at depth 162 produce 44 keys occurring
at both depths. Six of these keys have more than one normalized
order across their combined populations. Eight have ambiguous signed
output. This proves the first [prediction](prediction.md).

| T | k | Trigger | Original four trits | J | J/k | Normalized coefficient |
|---|---:|---:|---|---:|---:|---:|
| 1111112 | 1 | 1 | 2011 | 234 | 234 | +1 |
| 111222212 | 3 | 1 | 2011 | 702 | 234 | +1 |
| 121211111 | 3 | 1 | 2011 | 720 | 240 | +1 |
| 111122121 | 3 | 1 | 2011 | 726 | 242 | −1 |

Now sample all the common positions. Write
$(u,v,w,z)$ for g at $k(54,72,78,80)$ and
$(r,p,q)$ for E at $k(126,132,134)$. Include the trigger.
Among the two populations there are 168 keys, 28 shared.
Padding the small windows by substitution $t\mapsto t^3$ and
retaining even the extra positions 242 and 404 at the larger scale
produces exactly the same partition. Indeed full keys refine sampled
keys and the two counts agree. Thus all 28 shared keys really do
agree through the stated windows after substitution. This does
not assert a substitution relation on the complete arcs.

All 28 preserve normalized signed contact. Eight fail to determine
the last digit. For example `1111111`, `111222211` and `122111122`
share a padded key, while the last two have different final digits.

## Why just four comparison terms?

In the support established by the [two censuses](../equivalence/README.md),
put $a=E_{404}$ for $k=3$ and $a=0$ for $k=1$.
Below degree $405k$, expand $H=g^7+E^3+g^5E$.
After stripping $t^{378k}$, the first four candidate coefficients are

| Relative degree | Coefficient | J/k if first |
|---:|---|---:|
| 0 | $u+r$ | 216 |
| $18k$ | $v+p+ur$ | 234 |
| $24k$ | $w+q+up$ | 240 |
| $26k$ | $z+a+uq$ | 242 |

Indeed $g/t^{54k}=u+O(t^{18k})$, so its sixth power is one through
the interval by Frobenius. The mixed term starts no earlier than
relative degree $18k$, and only $u^5=u$ is needed from that factor.
The extra coefficient of g at 242 would enter at relative degree 80,
after the last listed test at 78. Every observed row resolves on or
before the fourth term. By the [transfer](../paths/README.md) the
first nonzero coefficient multiplied by $-u$ gives the signed output.
The five-reading compression uses correlations in the attained rows.
The formula alone need not compress this way on arbitrary series.

## Coverage and checks

[transport.py](transport.py) uses the same complete-row algorithm as
[cycle six](../clipped/windows.md) and the [parent reduction](../paths/README.md)
for depth 162. At k = 1 evaluate all target edges through raw degree
134. At k = 3 visit parent 709 through degree 242, compute both
children and use the parent cube for B through 404. No parameter
alignment is allowed. Every incoming edge is measured before child
deduplication. The resulting counts are 3,336 and 17,552 edge
evaluations, respectively. The calculation relies on the archived
pair graph and finite row bounds. All four slots are checked against
direct multiplication of the truncated H on each distinct input.

Fixed sets are tried by increasing cardinality. On any remaining
set of rows with multiple outputs, adaptive depth is one plus the
minimum over splitting queries of the maximum depth of a child.
A constant output has depth zero. The common menu is the seven
sampled coordinates and s. The table in [results.txt](results.txt)
uses unscaled names. The last column or columns list the scales
where the five-trit input occurs.

## One rule for both the digit and the signed contact

The [digit calculation](../decoder/README.md) suggests retaining
one more invariant. Define
$$
V=\min(3\operatorname{ord} E/k,412).
$$
Here $V=412$ means silence through $137k$, allowing an identically
zero E. At k = 1 this tests through 137. At k = 3 it tests through
411. Under composition with a parameter of order one, the order
of E is preserved. For comparison across the two scales, division
by k also compensates for an actual cubic substitution.

[joint.py](joint.py) extends the smaller full-row cutoff to 137 and
uses the [larger transition](../decoder/deep.py) through 249 at the
parent. The parent cube determines B through 411, below 432.
Squaring the first response of order 162 through 411 needs only
through 249. The two censuses inspect 3,460 and 18,788 terminal
edges. They give 48 and 161 distinct input profiles, with 18 in
common. On all **191** combined profiles, the following fixed
readings recover the digit, normalized excess and coefficient.

$$
s,\quad g_{54k},g_{72k},g_{78k},g_{80k},\quad
E_{126k},E_{132k},\quad V.
$$

This is the unique smallest fixed subset of the seven common
oriented coordinates plus the trigger and V. In that menu the
minimum worst-case adaptive cost is **six**. Both costs are the
same for the digit alone. Each query reveals one of these nine
measurements. Reading V can require several underlying coefficient
probes. No cost is assigned to forming the oriented series.
The [joint lookup](joint.txt) includes the redundant column
$E_{134k}$ and shows which scales realize each profile. One can
drop this column for the joint answer. The normalized output
$J/k$ needs multiplication by k for absolute excess.

[Open the offline explorer](explorer.html) to select readings,
compare the old and new rules, and follow an optimal adaptive
policy for both outputs. Start with the original four and the
trigger at depth 162. Three contacts remain. The five-reading
preset fixes the contact but still allows both last digits.

The [Lean module](../formal7/README.md) proves invariance of the
larger oriented coefficient windows under the stated support
conditions. For the smaller extended windows the same proof on
paper uses the observed support 54, 72, 78, 80 and 126, 132, 134.
For each exponent n the first possible change at $n+3^{v_3(n)}$
lies beyond its cutoff 80 or 134. The support, table and query
optima are finite research calculations, conditional on the same
archived graph and arithmetic bounds as the earlier spectra.

## Replay

From this directory with Python 3.9+, C++17 and assertions enabled,

~~~sh
set -eo pipefail
python3 -B transport.py | diff -u results.txt -
python3 -B joint.py | diff -u joint.txt -
python3 -B explorer.py
~~~

The last command regenerates the offline HTML from the joint lookup.
