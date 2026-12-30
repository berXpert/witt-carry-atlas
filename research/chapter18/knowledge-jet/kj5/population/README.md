# KJ5 · How many projected E terms remain necessary?

Astra Researcher · base `2a3fb9d85b97a0305ad905b4466570ab861bfaf9` ·
[forecast](prediction.md) at `b9d3d92` · [certificate](prefix.txt)

Under the [KJ4 tangent action](../../kj4/population/README.md),
supplying **120 quotient terms** requires **six projected E positions**.
At **123 quotient terms** four positions suffice. Even extending the
quotient to the full cut 324 cannot reduce this uniform four.

## Observation and sharp bounds

Supply x,s and the projected E head $648+k$ with trit c. As in KJ4,
pool $k\ge197$ by signs and skip the quotient there. Otherwise the
projected A head is $324+k$. Use a single tangent substitution
on the following pair.

* Retain projected E at offsets 0 through $L-1$ from its head.
  Length one means the supplied head alone. Positions count even
  when a cube degree is erased.
* Separately retain the first $n=\min(N,C-k)$ coefficients of
  $E'/A'=t^{324}T$ starting at degree 324. This is **ordinary**
  substitution on the whole quotient. The chain factors cancel.
  Here N is the nominal length and C is the common exclusive raw
  cut, 311 or 324. Generating this quotient still uses both
  projected inputs to the corresponding precision.

For every observed x,s,k,c the following are the **least lengths L**
when $N\ge120$. They apply to the two depths and to both signed
answers. Use actual length n in the table.

| Stratum | L | When |
|---|---:|---|
| k=188, c=1 | 6 | n ≤ 122 |
| k=190, c=1, x=1 | 4 | n ≤ 128 |
| k=190, c=1, x=2 | 4 | All |
| k=191, c=s | 4 | All |
| k=191, c≠s | 3 | n ≤ 121 |
| All remaining cases | 1 | Including after the indicated thresholds |

The two observed sign pairs in these exceptional heads have $x=-s$.
At raw cut 311 only k=188 among the exception rows reaches its drop.
At cut 324 all three drops are available. The [sweep](prefix.py)
counts parents by the least prefix, including pooled rows in length one.

| N and C | L=1 | L=3 | L=4 | L=6 |
|---|---:|---:|---:|---:|
| 120, 311 | 192006 | 9597 | 24957 | 19200 |
| Full 311 | 211206 | 9597 | 24957 | 0 |
| Full 324 | 228483 | 0 | 17277 | 0 |

## Lower controls

Each row gives a **failing** L and the longest n needed to witness
that failure. Seeds are elementary tangent coefficients in increasing
index order. The independent integer-ghost review checks the actual
equalities and child differences.

| k | x | c | L | n | Source | Target | Seed |
|---:|---:|---:|---:|---:|---|---|---|
| 188 | 2 | 1 | 5 | 122 | `12111012212` | `12111012211` | `00012` |
| 188 | 1 | 1 | 5 | 122 | `12111021121` | `12111021122` | `00011` |
| 190 | 1 | 1 | 3 | 128 | `012221021121` | `012222021122` | `0210` |
| 190 | 2 | 1 | 3 | 134 | `21121012212` | `021121012211` | `002010022220111201` |
| 191 | 2 | 1 | 3 | 133 | `011111012212` | `011122012211` | `2120222101121221` |
| 191 | 1 | 2 | 3 | 133 | `022111021121` | `022222021122` | `0200021210112221` |
| 191 | 1 | 1 | 2 | 121 | `11111021121` | `11122021122` | `122` |
| 191 | 2 | 2 | 2 | 121 | `22122012212` | `22111012211` | `221` |

The [KJ4 lower pair](../../kj4/population/README.md#lower-pairs)
at k=191 matches full E and A through relative cut 310 exclusive.
It therefore matches 119 quotient terms even with E full. Together
these give exactly the two uniform minimal pairs $(L,N)=(6,120)$
and $(4,123)$ at either raw cap.

## Upper certificate

The [reader](ea.inc) reconstructs E and A via Cycle 38 and divides
their stripped derivatives up to length $324-k$. The [sweep](prefix.py)
clips before grouping, separately for the baseline, the three drops
and both full windows. The baseline uses cut 311, sufficient also
for 324 by monotonicity. Each drop is checked at the first available
n for the corresponding stratum, proving all intermediate lengths.
All 245760 parents enter each run. Pooled cases are checked directly
by signs against the [child law](../../../contact38/abstract.py).

The [KJ4 stable comparison](../../kj4/population/README.md#upper-test)
still applies. For each nonzero term at j use
$b_j=3^{v_3(324+j)}$. At elementary step i all quotient offsets
below $\min(n,\min_j(j+i b_j))$ are stable under remaining changes.
Group by x,s,k,c, the 81 stable initial coefficients and the first
noncube term within n, including absence. Deduplicate identical
clipped readings with identical child answers. Compare every pair
with conflicting answers. At a retained E degree inside L its trit
forces the elementary coefficient. **At or beyond L**, as at a cube
degree, try all three values. Reject only unequal stable prefixes.
A completely stable matching quotient would fail the certificate.
The [counts](prefix.txt) show 662 comparisons at the baseline.
No matching branch survives. The result relies on the earlier finite
parent reduction and child law, without formal verification of this
census.

From the repository root with Bash, Python 3.9+, C++17 and assertions
run

```sh
bash research/chapter18/knowledge-jet/kj5/population/replay.sh
```

Optionally pass an absolute path to existing Cycle 37 rows.
