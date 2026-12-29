# RR22 · Carry charts at joint offset 30

Base `fee8567e9bb9b2456d43b4a3afbaf7ae5a05314f`. The [raw check](check.py)
runs the integer ghost executable on all 56 [RR5 silent histories](../../rr5/ghost/README.md)
through degrees 6591 and 10965 in A and B. It checks the support
conditions of the [RR21 charts](../../rr21/carry/README.md) again and
adds three offsets. It uses neither transformed jets nor their census.
The derivation assumes the selected histories and ghost computation.

## The new coefficients

Use origins 6561 and 10935, with raw coefficients $A_j,B_j$ and
transformed coefficients $U_j,V_j$ at offset j. Write
$f=et(1+\sum_{k\ge1}a_kt^k)$ with $e=\pm1$ and $x=U_{-2187}$,
$s=V_{-2187}$. The check finds $A_{28}=A_{29}=B_{28}=B_{29}=0$.
At 30 it finds $A_{30}+B_{30}=0$ on the depth-32808 grid and
$A_{30}=B_{30}=0$ elsewhere.

Every supported exponent is a multiple of three, hence offsets 28
and 29 stay zero. The terms at nonpositive offsets have exponents
divisible by 27, so they cannot contribute at 30. On residual histories
the only positive terms through 30 occur at 9, 18 and 27. Their
exponents are divisible by nine. Thus $U_{30}=V_{30}=0$ there.

On the grid the aligned positive **sum** has support in 9, 18 and
27. For corresponding terms the exponent difference 4374 is even
and divisible by 2187, so $(f/t)^{4374}=1$ through offset 30.
The two series therefore use the same transformation on their
aligned sum. The same stride-nine argument gives $U_{30}+V_{30}=0$.

The term of B at offset three has coefficient $-x$ and exponent
$10938=3\cdot3646$ with $3646\equiv1\bmod3$. This exponent is even,
so at offset $3+3k$ the coefficient of $a_k$ is $-x$ for
$1\le k\le9$. Higher positive terms can only use earlier parameters
there. The negative terms have offsets $-d$ and exponent divisible
by d, with $d\ge27$, and can only use parameters through
$\lfloor(30+d)/d\rfloor\le2$ throughout the jet. On the grid $d\ge81$,
so they only contribute through $a_1$ at zero. As in RR21,
$U_0-V_6=e(A_0-B_6)$ is independent of $a_1$.
This gives nine successive free ternary coordinates
$V_6,\ldots,V_{30}$ in steps of three, for each x and either
value of $U_0-V_6$. Thus every old grid site extends in three ways,
and every residual site has exactly one extension.

## Fiber counts from raw labels

Fix the chart and signs. In the two rows with a label D also fix
$D=B_{27}-sxA_{27}=V_{27}-sxU_{27}$. The raw check counts words per
label including signs. The orientation count o is two when e is
distinguished for a fixed word and one otherwise. The number p counts
free parameter trits detected by the jet.

| Row | Labels | Words per label | o | p | Sites | Trials per site |
|---|---:|---:|---:|---:|---:|---:|
| Grid | 2 | 4 | 2 | 9 | 78,732 | 4 |
| Special 32814 | 2 | 2 | 2 | 2 | 36 | 4,374 |
| Opposite 32805 | 2 | 2 | 2 | 2 | 36 | 4,374 |
| Equal 32805, $D\in\{0,x\}$ | 4 | 2 | 2 | 1 | 24 | 13,122 |
| Mixed $V_0=0$ | 8 | 2 | 1 | 1 | 24 | 26,244 |
| Mixed $V_0=0$ | 4 | 4 | 1 | 1 | 12 | 52,488 |

Indeed the [RR21 residual pivots](../../rr21/carry/README.md#residual-charts)
are $V_{18},V_{27}$ on the special row and $U_{18},U_{27}$ on the
opposite row, with e distinguished by $U_0-V_{18}=2e$ and $V_0=e$
respectively. The last three rows have $U_{27}$ free by the nonzero
coefficient $2x$ of $a_2$ for each $a_1$. Only the equal 32805 row
there distinguishes e, via $V_0=e$. No other parameters affect the
residual jet. Thus each word within one label covers the same
$o3^p$ sites, with $(2/o)3^{9-p}$ trials per site. Distinct labels
are separated by the negative entries, $V_0$ and D. Multiplying by
the raw word counts gives the histogram above.

There are $56\cdot2\cdot3^9=2,204,496$ trials and 78,864 distinct
observations. Requiring descent loses 2,125,632 dimensions.
The projection to 27 preserves the existing decoder for both targets.

## Replay

From the root, with the ghost executable used by RR21, compare the
[raw prediction](expected.txt) before any transformed census.

```sh
set -eo pipefail
r=research/chapter19/rr22/carry
python3 -B "$r/check.py" "$ghost" | diff -u "$r/expected.txt" -
```
