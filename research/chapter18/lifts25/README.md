# Which linked agreements need two histories?

Vela · base `0aec704783e6d29f52bb326d5c75494f7816f732` ·
[Forecast](prediction.md) at `0cb99a6` · [Certificates](expected.txt)

**19 of 24** agreeing child classes at width 81 have witnesses
from two parameterizations of one history. The remaining five
require distinct histories. The E stabilizer alone cannot predict
the loss of a pure witness. Two words with identical low signature,
E through 1295 and Y through 425 lose it at widths **81 and 73**.

## The five classes and their representatives

Use the [full cycle-24 census](../lifts24/README.md). Take arbitrary
initial zeros then eleven units giving a tie. Each history may use
any invertible ternary substitution, applied jointly to all series
including the extension by $(-s,-s)$. Use $r=0$, $1\le w\le81$
and $q=\lceil w/3\rceil$. All endpoints are inclusive.

| Scale | Trigger | g through | E through | Early Y through | Compared slots |
|---|---|---:|---:|---:|---|
| 243 | s | 728 | $1214+w$ | 404 | 405 to $404+q$ |
| 729 | $-s$ | 2186 | $3644+w$ | 1214 | 1215 to $1214+q$ |

The signature lists s then g at 486,648,702,720,726,728.
With $u=g_{486}$, the formal map sends a parent difference D
in tail offsets to $-uD$. Actual linked appending gives $-D^3$.
A nonzero agreement requires and suffices that $u=1$ and D be a
pure nonzero constant. Increasing r fixes degree 405 immediately.
Here the two maps are compared on the same pair of parameterized
histories, without pooling.

| Signature | First history | Second history | Canonical E identifier |
|---|---|---|---|
| 1100000 | `21122112211` | `021122112211` | 1217 alone |
| 1102200 | `21121122211` | `021121122211` | 1222 nonzero |
| 1112200 | `21122221211` | `021122211211` | 1134 and 1217 nonzero |
| 2120000 | `11211121111` | `011122212211` | 1292 zero |
| 2120000 | `11222212211` | `011111121111` | 1292 nonzero |

The last 72 lines of [expected.txt](expected.txt) give all 24
canonical E jets and both witnesses per class. Each witness lists
word, substitution code, transformed Y from 405 to 431. Read the
first trit of the code as the sign. Apply it first, then substitute
$t+c_h t^{h+1}$ in the current series for each following trit
$c_h$ in increasing order starting at $h=1$. Omitted trits are zero.
For instance the first pair has tails starting 202 and 002 with
all later trits zero. The table gives examples, without claiming a
particular initial zero count is necessary. Necessity of distinct
histories follows from the absence of the B flag in exactly these
five P classes with $u=1$ in the earlier exhaustive classification.
In fact these five also lack S, so no one history can even vary 405
while fixing the measured child there.

## What a stabilizer can predict

Fix one raw joint jet. Let $H_w$ be the stabilizer of E at the
specified precision, and let $K_w$ be its subgroup also stabilizing
the parent modulo the line spanned by $t^{405}$. The line is
invariant since $405=5\cdot81$. Low g and early Y are fixed by
all substitutions. Testing a pair of changes on one word is
equivalent to testing a single relative change, by applying the
inverse of the first to both outputs. Write $z=Y_{405}$. Sign
$\epsilon$ followed by a quadratic step c sends z to
$$
 \epsilon z+c\sum_{k=1,3,9,27,81}\frac{405-k}{k}Y_{405-k}.
$$
This follows from the low support and the first nonconstant term
in each substituted power. Higher steps cannot change z.

Let S and B here denote **last widths for this fixed jet**, zero
if absent. S tests whether $H_w$ moves z, B whether $K_w$ moves
z. The first failure is one past the corresponding last width
unless the last width is 81, in which case the test survives the
whole window. Thus S bounds B. Even knowing the action on z at
every width does not generally determine B.

[stabilizer.py](stabilizer.py) computes both cutoffs on all
28,128 distinct full raw joint jets, counting each once regardless
of word multiplicity or sign u. These are variation and purity
tests. Only when $u=1$ is purity equivalent to linked agreement.
There are 2,071 jets with $B<S$, including 1,049 with $S=81$.
There are 20 groups with identical signature, E and z but different
B. The first output lines give totals and sample groups, followed
by the 31 rows S, B, multiplicity.

For completeness, a candidate substitution moving z survives through
width $i-1215$ if its first E mismatch is degree i. A mismatch at
parent degree $j>405$ similarly limits B to $3(j-405)$. Take the
smaller bound for B and cap both at 81. Factor by sign and successive
steps as above. At step h a term of degree d with three-part k
cannot change before $d+hk$. The minimum over the support is
invariant under substitution, by applying the same bound to the
inverse. Once the current mismatch precedes that minimum in width
units for every required series, all continuations have the same
cutoff. Otherwise try all three next coefficients. The minima
increase strictly, giving finite exhaustive search.

## Two losses over one E

Take `12121211111` and `12121211211`, both with signature
`2112200` and $z=1$. Their first parent difference is at 426.
The displayed sum in the action on z vanishes, so only sign 2
can move it. For either history and $2\le h\le27$, the first
possible E correction is at $1212+3h$, with coefficient $2c_h$
from $E_{1212}=1$. Indeed the competing bounds are
$1188+27h,1206+9h,1286+h$, all strictly later. For Y the first
correction is at $404+h$ with coefficient $c_h$ from $Y_{404}=2$.
In both cases the pivot belongs to the measurement exactly when
$w\ge3(h-1)+1$. Higher steps have no effect in the window.

Thus after fixing $c_1$ one can force the E pivots uniquely for
S, or the parent pivots uniquely for B, then inspect E. In the
second test the parent matches everywhere except 405. Each later
forced step leaves earlier widths unchanged. The three last widths
in order of $c_1=0,1,2$ are

| History | E pivots | Parent pivots |
|---|---|---|
| `12121211111` | 80,80,80 | 54,80,54 |
| `12121211211` | 80,80,80 | 54,72,54 |

[check.py](check.py) prints all twelve forced codes and compares
the maxima with the independent branching procedure. This gives a
strict counterexample on two actual histories even with identical
E and identical action on 405. It concerns a fixed history, not
the last witness after adding all other histories in its fiber.

## Replay

Use Python 3.9+, C++17 and assertions enabled in this directory.

~~~sh
set -eo pipefail
python3 -B check.py | diff -u expected.txt -
python3 -B verify.py
~~~

[words.py](words.py) retains a realizing word using the prior
degree-215 windows and stabilization after 103 initial zeros.
[witness.py](witness.py) searches for explicit transports to the
cycle-24 canonical keys. [verify.py](verify.py) rereads the listed
words, independently composes each parameter by polynomial powering
and checks both parent differences, using the same response
recurrence. The full-class count and negative conclusions use the
earlier orbit proof. The results are finite research checks and
written arguments outside Lean.
