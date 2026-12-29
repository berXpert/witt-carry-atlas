# RR4 · When the sparse comparison falls silent

[Chapter 19](../README.md) · [Forecast](forecast.md) · [Ghost census](ghost/README.md) ·
[Plane study](planes/README.md) · [Lean scope](formal/README.md) · [Replay](replay.sh)

Base `755a76d017f48bfde232b25d9d819ccfca2651fb`. Forecast `09fb35d`
preceded the census. The [cost estimate](planes/estimate.md) at `07fb69a`
preceded plane enumeration.

**The slots determine when the first term appears, even when they lose
its coefficient.** The distinction occurs on four of the 5,504 ties in
the 8,192 thirteen-unit words. The equal-sign image also gives a depth
indicator that passes every tested plane sum and shared-line difference
despite requiring degree four. Both conclusions concern this finite
family with supplied signs in word coordinates.

## 1. What survives silence?

There are no zeros in the words. At a tie set $x=A_{1458}$ and
$s=B_{2916}$. Pair i consists of the coefficients of A and B at
$2187-3^{6-i}$ and $3645-3^{6-i}$ respectively, for i from 1 to 6.
Write $A_i,B_i$ for these slots below. The comparison is silent if
all sparse graph coefficients below 10935 vanish.

| Signs | Ties per fixed sign pair | Minimum prefix for depth | Full points | Silent words per sector |
|---|---:|---:|---:|---:|
| Equal | 1,344 | 4 pairs | 275 | 2 |
| Opposite | 1,408 | 3 pairs | 352 | 0 |

The [Lean result](formal/README.md) classifies silence precisely by
equal signs and the prefix $x(0,2,1,0,0,1,1,1)$. It proves the
thresholds in the sparse model with silence given a separate label.
Both lower bounds have nonsilent witnesses. The [integer calculation](ghost/README.md)
uses parents through 4373 inclusive and the unprojected graph H below
11664. It confirms all 5,500 nonsilent heads and resolves every silent
case at $h=10962$, exactly 27 beyond the sparse boundary.

For example `2122221212111` and `2122222212111` both have signs
$(1,1)$ and six pairs `021001110000`. Their leading trits are 1
and 2. The same phenomenon occurs for the negated words. In all four
cases the coefficient of $t^{10962}$ is x times the seventh digit,
as can be read off the [four rows](ghost/expected.txt). The seventh
digit is free in the Lean pattern. Even six pairs cannot recover it
on this fiber. Under [Paper III §2](../../chapter18/papers/III.md#2-transfer-to-the-final-word),
all four give $J/d=(10962-4374)/275562=122/5103$ at the prescribed
entrance. The transfer is external to this parent calculation.

## 2. How many individual slots recognize silence?

Here the task is the single indicator of silence on the equal-sign
image, with no rejection off that image. Allow any fixed subset of
the twelve raw slots and no preprocessing that reads other coordinates.
Number them $A_1,B_1,A_2,B_2,\ldots,A_6,B_6$, starting at one.
The last coordinate is zero. The two equal-sign images coincide after
multiplying by x.

| Allowed total degree | Minimum slots | A choice of slots |
|---|---:|---|
| At most two | impossible | even with the full input |
| Three | 10 | 1 through 10 |
| Four | 5 | 1, 7, 8, 9, 10 |
| Five or unrestricted | 4 | 7, 8, 9, 10 |

[Exhaustive check](silence.py) · [Deletion and subset tests](silence.txt).
The silent observation is a single point among 275. No subset of three
coordinates isolates it. Nine four-coordinate subsets do so, and every
one needs degree at least five. A quartic works on the five displayed
slots. For cubics we delete each nonconstant slot in turn. Omitting any
of the first ten makes interpolation impossible even with all the other
slots supplied. Omitting slot 11 succeeds. The test reduces the augmented
evaluation matrix over the ternary field and verifies a solution whenever
one exists. This establishes the bounds for coordinate readings only.

## 3. Which depth functions are cubic?

A function on depths must take equal values on depths linked by a common
observation. Merge those labels transitively before asking about
interpolation. At each prefix the following rule holds for the resulting
functions on reachable points.

* The value at 10206 is free. Its indicator is the square of the first
  graph coefficient.
* The remaining values must all agree, with one exception. For equal
  signs at five or six pairs the value at 10962 is also free.

For example the 10962 indicator costs degree four at the fourth pair
and degree three at the fifth. The 10926 indicator costs degree four at
all three equal-sign cuts where it descends. Yet every contained plane
and every tested shared-line difference gives zero on it. This refutes
the forecast even on depth functions alone.

The table compares dimensions over the ternary field. Each triple gives
the rank of contained plane sums, then the rank after adding differences
of plane sums with a common incomplete line, then the rank of all cubic
constraints. The last column restricts these three spaces to readable
functions of depth. Its last number is the dimension of such functions
modulo those represented by cubics. The two sign representatives were
checked separately.

| Signs | Pairs | Points | All functions | Depth functions |
|---|---:|---:|---|---|
| Equal | 1 | 9 | 1 / 1 / 1 | 0 / 0 / 0 |
| Equal | 2 | 80 | 49 / 49 / 49 | 1 / 1 / 1 |
| Equal | 3 | 240 | 58 / 162 / 162 | 2 / 2 / 2 |
| Equal | 4 | 274 | 11 / 16 / 117 | 2 / 2 / 4 |
| Equal | 5 | 275 | 11 / 16 / 32 | 2 / 2 / 3 |
| Equal | 6 | 275 | 11 / 16 / 32 | 2 / 2 / 3 |
| Opposite | 1 | 9 | 1 / 1 / 1 | 0 / 0 / 0 |
| Opposite | 2 | 81 | 50 / 50 / 50 | 1 / 1 / 1 |
| Opposite | 3 | 299 | 221 / 221 / 221 | 4 / 4 / 4 |
| Opposite | 4 | 350 | 49 / 74 / 193 | 4 / 4 / 4 |
| Opposite | 5 | 352 | 48 / 71 / 109 | 4 / 4 / 4 |
| Opposite | 6 | 352 | 48 / 71 / 109 | 4 / 4 / 4 |

The [plane certificates](planes/expected.txt) include separating weights
and functions for every failed span. At full opposite signs the tests
miss 38 constraints in general, but capture every constraint on depth.

## 4. Independent rank calculation

[Moments](moments.py) uses the [RR3 row selection](../rr3/moments.py)
for six pair steps, restarting from the seed at each new degree. On a
fixed sign sector each transition is affine. Pullback preserves the
degree bound, so a basis of evaluation rows still spans after each
transition. Stop at the first repeated rank. The column space is then
closed under multiplication by each coordinate and contains 1, so all
point functions are spanned. The opposite-sign second image is the full
four-trit grid and needs degree eight, verified by the repeat at nine.

[Direct evaluation](readings.py) compares the resulting point sets and
ranks with the [ghost observations](ghost/rows.txt) at all 24 cuts.
It selects a monomial basis in increasing degree and inverts the
evaluation matrix. For the indicator of each merged depth group, the
last nonzero basis coefficient gives the minimum degree. Applying the
inverse to all group indicators and keeping only rows above degree
three gives equations for cubic representability. The [output](expected.txt)
lists their reduced row basis in group order. For example `010020`
requires equality of the second and fifth values modulo three.
The plane study checks this space separately via the annihilator.
These rank and interpolation computations are finite checks outside Lean.

## Replay

From the root run `bash research/chapter19/rr4/replay.sh`. Add `--quick`
to recompute integer ghosts only on the four silent histories, retaining
the full sparse, interpolation, plane and Lean checks. See [dependencies](../../../CHECKS.md#chapter-19-rr4).
