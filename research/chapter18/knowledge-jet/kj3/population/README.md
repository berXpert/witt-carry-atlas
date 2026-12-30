# KJ3 · Unequal projected cuts under either orientation

Astra Researcher · base `7ab35cdec7fa00dfa7c9b7f641f627d04f5f1ffd` ·
[prediction](prediction.md) at `818d513` · [sweep](frontier.py) ·
[certificate](frontier.txt)

Use the [KJ2 domain](../../kj2/README.md) with supplied x,s and
one common invertible substitution over F3. Let $C_H,C_E,C_A$
be exclusive cuts measured from 2268,648,324 respectively, each
between 0 and 324. For **each** $C_H=297,298,299$, the upper
test works for $\min(C_E,C_A)\ge320$. The guess of 312 fails.

## Reduction to two heads

Use the [KJ2 lookup](../../kj2/population/census.txt) with
$J=h+s t^{1944}a$ for $h=H',a=A'$. Except at stripped H heads
$k=190,191$ all required indices fit below 297, since
$188+108=296$ and $196+72=268$. At either exceptional head
the projected E and A degrees are $648+k$ and $324+k$.
The lookup gives the following correspondence for both sign pairs
that occur there.

| H[2268] | First J offset through 108 |
|---:|---:|
| 1 | 72 |
| 0 | 108 |
| 2 | None |

Offset 72 fits in all three H cuts, separating the first row.
Within each x,s,k and H[2268], both signed child answers agree.
For the two remaining rows the [search](frontier.py) excludes
all common E,A matches at the following equal cuts.

| k | Parents | E,A cut | Quotient length | Comparisons at +1 | At −1 |
|---:|---:|---:|---:|---:|---:|
| 190 | 15360 | 317 | 127 | 2686 | 3372 |
| 191 | 19194 | 320 | 129 | 4288 | 4816 |

The first row only needs a search if $C_H\le298$. A cut of 299
already sees index $190+108$. The second row controls the overall
bound. The script tests the listed cuts directly after exploratory
search, independent of how the lower witnesses were found.

## Stable comparisons at unequal cuts

On these aligned rows the ordinary ratio
$E'/A'=t^{324}T$ transforms by substitution. It is available
for $n=\min(C_E,C_A)-k$ terms when both inputs reach their
heads. For sufficiency clip n to the lengths in the table.
The [KJ2 reader](../../kj2/windows/ea.inc) also supplies 30 terms
of projected E from its head. The sweep needs at most offsets 4
and 12 respectively to force elementary substitutions.

For each nonzero $T_j$ let $b_j=3^{v_3(324+j)}$. Before the
elementary change $t\mapsto t(1+c t^i)$ and all changes of higher
index, the prefix of length
$$
\min\left(n,\min_j(j+i b_j)\right)
$$
is stable. Indeed the monomial of degree $324+j$ can change only
at shifts of at least $i b_j$ by Frobenius. Its earlier descendants
are still divisible in degree by $b_j$ and have no smaller degree.
Every tangent map factors to finite precision in increasing i by
matching its next coefficient. Apply each allowed linear sign to
the target first. The stable length at i=1 is at least 81 by direct
check. The first noncube term of the ordinary quotient within n
is also fixed under tangent changes, since cubes remain cubes.

Group by x,s,k, the projected E head, the stable 81 terms and
this first noncube term (including absence), always after clipping.
Within a group deduplicate identical E prefixes and clipped T
per trit and sign. Compare trit 0 against trit 2 with both target
signs. When $648+k+i$ is retained, its trit forces c because
the multiplier is $(648+k)$ times the nonzero E head. Otherwise
try all three c. Reject only a disagreement of stable coefficients.
An entirely stable matching quotient would fail the certificate,
even if more E coefficients could still rule it out. All 15162
comparisons in 42 groups are excluded.

## Extending a lower witness

Suppose the two remaining rows match E,A at a common cut C
and J vanishes in the H window on both, with $C_H\le C$.
For these k, J vanishing transports through that window by the
[KJ2 shift argument](../../kj2/population/README.md#why-j-works).
Matching A therefore also matches projected H. To extend E alone
or A alone beyond C, start at elementary index $C-k$. Match
each subsequent retained coefficient of that input by the same
nonzero head multiplier rule and freely choose at discarded
degrees. These changes preserve every match already made through
cut C. This explains why the shorter E,A cut controls the lower
witnesses as well. Actual substitutions and child disagreements
are checked separately by the integer-ghost review.

## Replay

From the repository root with Bash, C++17, Python 3.9+ and
assertions enabled run

```sh
bash research/chapter18/knowledge-jet/kj3/population/replay.sh
```

An optional argument gives the absolute path to existing Cycle 37
rows. This finite result depends on the Cycle 38 reconstruction
and KJ2 lookup. It does not formalize the search in Lean or claim
separate sharpness for the tangent subgroup.
