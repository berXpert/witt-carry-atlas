# KJ4 · Tangent prediction from E,A alone

Astra Researcher · base `d37490ec2070022e292a1b300975f07e2d68fa5a` ·
[prediction](prediction.md) at `5c44957` · [certificate](tangent.txt)

On the [KJ2 population](../../kj2/README.md), supply x,s and use one
common **tangent** substitution on the projected inputs. With H omitted,
E and A each need exactly **311** as the relative exclusive cut,
i.e. E below 959 and A below 635. The forecast of 312 was conservative.
In fact whenever the H cut is at most 299, the two remaining cuts
must both reach 311. This holds for both depth and signed prediction.

## Upper test

Read k from the first projected E degree minus 648. Pool the 81921
rows with no such degree below 845. Each of the four x,s keys there
has only one pair of signed answers. For smaller k the projected A
head is at $324+k$ on every row. The [reader](ea.inc) computes
$E'/A'=t^{324}T$ by division of the aligned derivatives. Use only
the following lengths, including the leading term.

| k | Projected E from its head | T | Last relative index needed |
|---|---:|---:|---:|
| 152,154,155,160 | 6 | 118 | k+117 |
| 188 | 6 | 118 | 305 |
| 190 | 6 | 118 | 307 |
| 191 | 6 | 120 | 310 |
| 196 | 6 | 115 | 310 |

The six E terms are retained alongside T. Computing T still requires
both full indicated lengths from E and A. The division cancels the
chain factor, so the quotient transforms by ordinary substitution.
Projection does not affect derivatives. H contributes no reading,
including in the choice of k.

The [sweep](tangent.py) evaluates both child answers from the
[Cycle 38 law](../../../contact38/abstract.py) on all 245760 rows,
including the fixed initial zero state. It uses the
[KJ3 stable prefix argument](../../kj3/population/README.md#stable-comparisons-at-unequal-cuts)
without flipping signs. For each nonzero $T_j$ set
$b_j=3^{v_3(324+j)}$. Before step i the fixed prefix length is at least
$$
\min\bigl(\operatorname{length}(T),\min_j(j+i b_j)\bigr).
$$
This follows by Frobenius on each initial monomial and its descendants.
At step one the length is at least 81 on all retained rows. Group by
x,s,k, the E head trit, that 81-term prefix and the first noncube
term within T if present. The latter survives tangent substitution
because cubes stay cubes. Deduplicate identical retained E,T and
answer pairs within groups.

For each conflicting pair, try elementary tangent changes
$t\mapsto t(1+c t^i)$ in increasing i. Every tangent map factors
this way to finite precision. At a retained E degree the head forces
c. At a discarded degree try all three values. The script fails if
it ever needs a retained E coefficient beyond the six supplied, or
if a stable quotient matches throughout. All **732** comparisons
after grouping into 121 keys are excluded. The 200 at k=155 fail
before any retained E change is forced. At 188,190,191 the last
forced indices are 5,3,3 respectively. The census relies on the
earlier parent and child reductions and does not formalize the search.

## Lower pairs

Exploratory search found the following pairs. The seed lists the
initial c values for matching the source to the target. Extend it
by matching either E or A to full cut 324, choosing zero at discarded
degrees. The integer-ghost review checks both choices directly.

| k | Source | Target | Seed | H cut | Shorter E,A cut |
|---|---|---|---|---:|---:|
| 188 | `12111012212` | `12111012211` | `0001` | 296 | 305 |
| 190 | `12212012212` | `12212012211` | `01` | 298 | 307 |
| 191 | `011111012212` | `011122012211` | `21` | 299 | 310 |

Each pair exchanges depths 6804 and 7128 at x=2,s=1. In particular
the final pair excludes both (299,324,310) and (299,310,324) in H,E,A
order. By monotonicity it excludes every smaller triple under either
of these bounds. The H agreement follows also from the
[KJ2 shift](../../kj2/population/README.md#why-j-works) because J
vanishes below the indicated H cut. No sharpness of the six-term
auxiliary E prefix is asserted.

## Replay

From the repository root with Python 3.9+, assertions, Bash and C++17
run

```sh
bash research/chapter18/knowledge-jet/kj4/population/replay.sh
```

Optionally supply an absolute path to existing Cycle 37 rows.
