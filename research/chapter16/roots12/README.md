# Length twelve tests the excess forecast

Base `5caaa32333417d2be7aa7201d071ede90aa3507f`. Both frozen Chapter
16 predictions hold. The [depth law](../balance/README.md) applies
to every generated stem in this finite check, and no additional high
stem occurs.

| Target | Forecast | Result |
|---|---:|---:|
| High F stems | 17,126 | 17,126 |
| High G stems | 17,126 | 17,126 |
| Last-sign pairs with unequal high orders | 3,660 | 3,660 |

The census covers all 531,441 ternary words of length twelve including
leading zeros. Of these, 157,030 end in a unit and have orders $(m,2m)$.
Write f and g for the descending and companion response orders, and
r for the delayed child order at the stem. High means strictly above
$7m$. A root here means a qualifying stem that cannot be written as
a shorter qualifying stem followed by zero and a sign.

## Where the counts come from

* 115,194 roots have $6m<f=g<7m$.
* 7,584 roots have $f=g=7m$.
* Each of 17,126 qualifying parents supplies two more stems. Their
  larger orders are $8a+f_{parent}$ and $8a+g_{parent}$ at parent
  depth a. Exactly 3,660 parents have unequal orders. These are the
  two extensions of each of 1,830 qualifying stems at length eight.

The largest ratio of either order to depth is $509/64$. The checks
enforce $6m<f,g<8m$ throughout the even levels through twelve.
The root result resolves the extra cases at this length only. It does
not classify roots at arbitrary depth.

## Evidence and dependencies

This is an exhaustive calculation combining direct ghost measurements
and written identities. The [replay](check.py) verifies the row bounds
$W_0>4m$, $W_1\ge8m$, $W_2\ge12m$ for every qualifying even stem.
The two-step window inequality supplies the remaining companion bounds.

For roots of length twelve, the computation splits as follows.

| Test | Roots | Order data |
|---|---:|---|
| $r<3m$ and $W_0>2m+r$ | 62,250 | [Transfer](../transfer/README.md) gives $f=4m+r$ |
| $r<3m$ with smaller window | 52,944 | Direct F scan |
| $r\ge3m$ | 7,584 | Direct F and G scans |

For both short rows f is below $7m$, so the
[companion comparison](../origin/README.md) gives g equal to f.
The final row gives $f=g=7m$ in every case.

The calculation starts at length two and proceeds by even lengths.
The atlas directly verifies f through length ten and g through eight.
At ten the 800 boundary roots get an additional direct scan. All
generated orders are computed from their parents using the
[written proof](../balance/proof.md). A separate direct check of both
orders at length twelve uses the first lexicographic parent of each
depth and delayed sign, then both extensions. All 188 stems agree.
This sample checks the implementation. Coverage of the other generated
stems relies on the proof.

## Replay

Use Python 3.10+, g++, GMP, OpenMP and atlas1 through atlas12 in /tmp.
Run from the repository root with assertions enabled.

```sh
D=research/chapter16/roots12
OMP_NUM_THREADS=6 python3 "$D/check.py" /tmp > /tmp/roots12.txt
diff -u "$D/results.txt" /tmp/roots12.txt
```

The [output](results.txt) lists the fresh scan sizes and the even-level
counts. The driver reuses the [targeted scan](../mirror7/gen.py) in
a temporary directory, extending the powers of three through index 18
for the length-sixteen companion. Unresolved branches are rescanned
at double precision until each requested order is witnessed.
