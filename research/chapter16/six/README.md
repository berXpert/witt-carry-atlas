# Six digits · sparse recovery without a degree cap

Base `56840a0d11f89fe912ec392505dcf83515701afa`. Use the [all-word
sparse model](../sparse/README.md) on 194 tie words and all child
degrees 0 through 6560. One degree measures both signs. These are
finite bounds over the ternary field. The exact minima remain open.

| Reading | Lower | Upper | Previous window minimum |
|---|---:|---:|---:|
| Numeric | 5 | 70 | 71 through degree 83 |
| Indicator | 4 | 21 | 21 through degree 38 |

The 70 numeric readings are **12 through 78 plus 116, 137 and 1244**.
The unrestricted problem differs strictly from the earliest-window
problem even at six digits. The indicator upper bound uses the
[previous schedule](../sparse/README.md).

## A mixed three-degree obstruction

Work modulo the known signed marginal columns. The space D of joint
edge columns in this quotient has dimension three. Write H for the union
of spans of the four indicator columns at each single degree and N for the
corresponding two-column numeric union. Both sets contain zero and are
closed under negation. Since a numeric value is the difference of the
two nonzero indicators, N lies in H.

**Finite check.** The only element of D in N + H + H is zero.

This rules out three indicator degrees as follows. Suppose such a schedule
spans D. Choose linear expressions for a basis of D and extend linearly.
On the first degree the four coefficients may be expressed in the basis
of functions x and x² on each sign, since the two nonzero indicator
functions span those functions on the ternary alphabet. The map from
D to the two square coefficients has a nonzero kernel vector. Its first
degree contribution is numeric, giving a contradiction. Likewise any
four numeric degrees spanning D admit a nonzero vector annihilating the
first degree's two coefficients. The remaining three contributions lie
in N + N + N, again impossible.

## Replay

After reducing modulo marginals, record each vector by its remainder
modulo D and its three original D-pivot coordinates. This is an injective
linear coordinate change. Python checks that no remainder occurs with
conflicting pivot coordinates within H, ruling out two-degree differences.
The sizes of N and H are 39,077 and 364,889. For every nonzero n in N
up to sign and every h in H, C++ looks up the remainder of n+h in H.
Whenever a match occurs the pivot coordinates also agree. Thus n+h
minus that match cannot be a nonzero vector in D. The zero-n case
is the two-degree check. Hashes only filter candidates. All four
64-bit words of each residue mask are compared on a candidate match.

Run from the repository root with Python assertions enabled. The C++
stage examines over seven billion pairs and may take several minutes.

```sh
D=research/chapter16/six
T=$(mktemp -d)
python3 "$D/check.py" > "$T/sets"
c++ -O3 -std=c++17 "$D/hot.cpp" -o "$T/hot"
"$T/hot" < "$T/sets"
```

Expected output is `No triple, 384427 vectors`. The count combines
19,538 nonzero numeric representatives and all 364,889 histogram
vectors, including overlap. No Lean verification is claimed.
