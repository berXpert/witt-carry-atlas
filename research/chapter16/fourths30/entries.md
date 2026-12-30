# Where the four-thirds test starts

[Cycle 30 notation and proof](README.md) · [Inputs](trees.py) · [Results](results.txt)

**Exclusion with no bound on subsequent unit pairs.** Take the
following initial states $z$ on the growth domain.

1. All 2,199,916 words $z=ua0p$ from the construction below with
   $1\le |u|\le13$, allowing leading zeros.
2. The 88 states of length at most thirteen ending in exactly two
   units.

Starting from any of these words, append any number of pairs of
units. Whenever the resulting word is a tie, append its delayed
digit to get $v$. Then $3e(v)=4d(v)$, but neither $v0b$ nor
$v0bcd$ can be a high tie for any units $b,c,d$.
This includes every state of length at most thirteen as a starting
point. The computation checks that every longer terminal run there
strips back by pairs and that every one-unit state there is of the
first form. This gives no length cutoff on the subsequent run.
Other possible starting words beyond the survey remain open.

## A test on the earlier word alone

Use the [three-unit setup](../converse/README.md#three-units) at $u$.
Take $k=d(u)$ and use $O(r)$ for order at least $rk$.
Choose $a$ so that $T=A(ua)$ has order $2k$ and $U=B(ua)$ has
order $3k$. The choices are as follows.

- For a unit-ending $u$, take $e(u)\ge2k$ and any fast $a$.
  Put $L=A(u)$.
- For $u=w0$ take $e(w)=k\le d(w)$ with $w$ ending in a unit.
  Either $a$ works. Put $L=B(w)$.

Write $c=\operatorname{lc}T$ and $\delta=o(T-cL^2)-2k>0$.
For a unit-ending $u$ this is the excess of the larger child
order over $2k$ at a tie, or $e(u)-2k$ otherwise. In the second
case, if $d(w)>k$, $\delta=d(w)-k$ whenever the latter is below
$k$. At equality use $\delta=o(A(w)-B(w))-k$ under the same
cutoff. A lower bound of $k$ suffices when the indicated difference
is later. This follows by factoring $A(u)^2-L^2$, since
$B(u)=O(3)$ and $d(u)=k$.

For either $p$, $z=ua0p$ is a tied state with $m=4k$,
$\alpha=-p$, delayed digit $p$. Its excess in (1) satisfies
$$
 j=\min(9\delta,2k)\qquad\text{unless}\quad 9\delta=2k.
$$
In fact $U=L^3+O(4)$. Put $N=T+U$ and $V=B(ua0)$.
By [growth](../../../exploration/growth.md#simultaneous-induction)
$V=T^3-TUN+O(9)$ and $C(ua0)=U^3+O(12)$.
The [repeated digit formula](../../../exploration/growth.md#3-which-triples-still-need-work)
gives
$$
 M=V-pN^2=-pT^2+O(5),\qquad
 D=U^3+N^2(N^3-V)+O(12)=L^9+T^4 L^3+O(12).
$$
Consequently $D^4-\alpha M^9=L^{36}-T^{18}+T^4L^{30}+O(39)$.
The difference of the first two powers has order $36k+9\delta$
by factoring the difference of squares and taking ninth powers.
The third term starts at $38k$, proving the formula.

This gives a length-independent exclusion for this construction:
only $9\delta=2k$ or
$9\delta/k\in\{1-3^{-r},1-2\cdot3^{-r}:r\ge1\}$ can survive.
Indeed $k\le j<3k$ fails (1) and can never improve to a match
at a later tied state. For $j<k$ apply (3).

## Finite replay

The counts for the two kinds of $u$ are 2,146,148 and 53,768.
The equality input for the second kind uses all 4,320 nonrising
pairs in the [Cycle 29 survey](../converse29/zero.md). No parent
hits $9\delta=2k$. For the remaining exceptions in (3) the checker
uses both integer coordinates of $z$ strictly below $12k$, sufficient
for (1) after stripping leading monomials. It also tests the 88
two-unit states directly. Across 5,792 checks the largest exclusive
cutoff is 11,664. The inverse fourth root is obtained by doubling
precision with the Newton correction for $\alpha M S^4=1$ before
taking principal parts. The checker tries three rounds of leading
pole cancellation and requires a contradiction on every candidate.

From the root with Bash, Python 3.10+, C++17 and GMP, point `A` at
[atlas1 through atlas13](../census13/README.md#replay). Keep assertions
enabled and adjust GMP paths if needed. The requests can be run in
parallel provided their original order is restored.

```bash
set -eo pipefail
D=research/chapter16
T=$(mktemp -d)
c++ -O3 -std=c++17 "$D/converse29/jets.cpp" -lgmpxx -lgmp -o "$T/jets"
python3 -B "$D/converse29/survey.py" "$A" "$T/jets" > "$T/survey"
c++ -O3 -std=c++17 exploration/fast_suffix.cpp -lgmp -o "$T/ghost"
python3 -B "$D/fourths30/trees.py" "$A" "$T/survey" --emit > "$T/requests"
"$T/ghost" < "$T/requests" > "$T/records"
python3 -B "$D/fourths30/trees.py" "$A" "$T/survey" "$T/records" |
    diff -u "$D/fourths30/results.txt" -
```

The Python run rejects 88 records by (3) alone. When checking the
largest residual pole before each subtraction it detects 5,144
obstructions in round one and 560 in round two.

[An independent calculation](poles.cpp) uses the same ghost output.
It computes two successive inverse square roots via $r=f r^3$
for the monic unit series satisfying $f r^2=1$. It runs the pole
test on all 5,792 records and compares the remaining pole with the
largest available in the next round immediately after each round.
This detects 5,776 obstructions in round one and 16 in round two.

```bash
c++ -O3 -std=c++17 "$D/fourths30/poles.cpp" -o "$T/poles"
"$T/poles" < "$T/records" | diff -u "$D/fourths30/poles.txt" -
```
