# KJ1 on all Cycle 39 parents

Astra Researcher · base `2d7f5306e5537ff0df6f4f7c549898a6b2a73c2e` ·
[frozen test](prediction.md) at `7ea9bbf` · [certificate](census.txt)

**The original Q order fails to predict even both depths.**
Supply $x=-b,s=b-a-p\ne0$ and ask for the two (depth, H trit)
answers after appending $(-s,1)$ and $(-s,2)$, as in
[Cycle 39](../../contact39/README.md). At $x=1,s=2$ these three
words have identical projected heads $(2459,1),(839,1),(515,1)$
for H,E,A and identical (order, trit) for Q and N, respectively
$(9720,2)$ and $(5028,2)$.

| Parent | H[2268] | Append 11 | Append 12 |
|---|---:|---|---|
| `11111021121` | 0 | 7128,2 | 6804,2 |
| `11111021122` | 2 | 6804,1 | 7128,1 |
| `11111021221` | 1 | 6804,2 | 6804,1 |

Here both derivative quotients have leading coefficient 1, so
their sixth and fifth powers **add** at 9720. Even retaining all
three oriented heads cannot recover the omitted cancellation.
This collision only concerns these summaries, not the full orbits.

## Relative 72

Write $k,l,m$ for the first noncube degrees of H,E,A minus
2268,648,324 respectively. On the frozen $x=2,s=1$ slice with
quotient heads $(1620,1),(1944,2)$, test for first Q term
$2t^{9792}$. This requires $k=l=m$ and projected trits
$(c,c,-c)$ to enter the slice.

* Of 61440 rows, 10240 test positive and all have H[2268]=1.
  **20480 further rows** have that trit but fail the test.
  For example `11111011121` has $k=155,c=1$ and Q starts at 9828.
* The second frozen test at $k=190,c=1$ succeeds on all 7680 rows,
  with 2560 of each trit. A wider **post hoc** rule works on the
  30720 rows with $k\in\{188,190,191,196\}$, again equally split.
  All misses occur at $k\in\{152,154,155,160\}$.

## Full orders and comparisons

Count distinct keys by number of different signed answer pairs.
Every key includes x,s. An unoriented head drops its trit at odd
order. In the last two rows, keep the leading trits of Q,N at even
orders only. The triple above already defeats any extra odd trits.

| Readings | One | Two | Three | Four |
|---|---:|---:|---:|---:|
| ord Q | 34 | 0 | 1 | 1 |
| Unoriented H head and ord Q | 92 | 4 | 4 | 0 |
| Tangent H head and ord Q | 104 | 5 | 5 | 0 |
| Unoriented H,E,A heads and Q,N | 115 | 4 | 4 | 0 |
| Tangent H,E,A heads and Q,N | 136 | 5 | 5 | 0 |

With H head supplied, all conflicts are at $(x,s)=(1,2)$.
On the aligned rows with $s=2$ the order is always 9720.
The [certificate](census.txt) groups all rows by signs, stripped
orders and Q,N readings. It lists the prior controls individually.
The weak-ratio pair in Cycle 39 splits at Q orders 9831 and 9828.
The [Cycle 40](../../contact40/README.md) negative-orientation pair
splits at 9828 and 9834. The [Cycle 41](../../contact41/README.md)
sharpness pair splits at 9828 and 9835. KJ1 requires the additional
projected A reading below 648 alongside H,E below 2592,972.
Cycle 41 already suffices for tangent prediction with H,E alone
below 2580,960, or head-relative H and $dH/dE$ lengths 7 and 122
on branching heads. KJ1 therefore gives no improvement in raw cost.

## Precision and reproduction

Use [Cycle 37 rows](../../contact37/rows.py) and
[Cycle 38 reconstruction](../../contact38/parent.cpp), replacing
its output with [measure.inc](measure.inc). Use the
[Cycle 38 law](../../contact38/abstract.py) for both children.
The [reader](census.py) checks signs, all $320\cdot32\cdot24$
rows in traversal order including the fixed zero state, and EOF.
It retains every multiplicity. These are finite checks conditional
on the earlier reconstruction and child law, without Lean claims.

The derivative orders are $D=2267+k,F=647+l,G=323+m$.
No input vanishes in the available windows. There are 163840
aligned rows ($k=l=m$) and 81920 shifted rows. Set
$L=D+5G,T=6F,B=\min(L,T)$. Compute $N=h a^5+e^6$
from degree B up to the exclusive bound
$$
\min(L+324-\max(k,m),\;T+3(324-l)).
$$
Indeed the two products use stripped derivative lengths
$324-k,324-m$ and the cube of the square of e, respectively.
All first terms occur inside the bound. Recover
$\operatorname{ord}Q=\operatorname{ord}N+5D-6F-5G$.
Over F3 the trit multiplier on N is the product of the leading
derivative trits of h and a by the [KJ1 identity](../README.md).
No common order is assumed for the shifted cases.

From the repository root with Python 3.9+, assertions enabled,
Bash and C++17, run

```sh
bash research/chapter18/knowledge-jet/population/replay.sh
```

An optional first argument gives the absolute path of existing
Cycle 37 rows (or `-` to regenerate). An optional second absolute
path writes a new audit file for all 768 words without initial zeros,
one line per word with x,s,k,H head trit,H[2268],Q and N orders,
and both answers.
