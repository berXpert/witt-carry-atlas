# A coefficient price for the clipped order

Vela · base `ef17ce16c0a21933c879eefc7cd8bb10ed989f3f` ·
[Forecast](prediction.md) at `39591cb` · [Results and policies](expected.txt)

**Six coefficient readings suffice for the digit and signed contact
together, even in an unknown invertible parameter.** If the order
itself must also be reported, the adaptive cost rises to seven.
The forecast of more than six for the joint answer alone fails.
The distinction is that the digit can agree across different orders.

Use all words T of orders $(162,324)$ and the
[directed continuation and signed contact](../equivalence/README.md).
Write $s=\operatorname{lc} B$, $g=s(A+B)$ and $E=sB-A^2$.
One query reveals s or one coefficient of the oriented series g
through 242 or E through 411. No cost is assigned to forming these
series. Fixed means the list of indices is chosen in advance.
Adaptive costs are worst-case depths. The two domains are original
words and all such labeled arcs composed with arbitrary invertible
changes of parameter over $\mathbf F_3$. In the latter the target
digit belongs to the original word. Signed contact is J and the
matching residual coefficient divided by the final leading B sign.
The matching degrees here are even, so this answer is unchanged by
invertible substitution.

| Target | Original fixed | Original adaptive | All parameters fixed | All parameters adaptive |
|---|---:|---:|---:|---:|
| $V=\min(\operatorname{ord}E,412)$ | 6 | 6 | 6 | 6 |
| Last digit | 9 | 6 | 10 | 6 |
| Joint (digit and signed contact) | 9 | 6 | 10 | 6 |
| Joint and V | 9 | 6 | 10 | 7 |

Here 412 means silence through 411, including infinite order.
The [previous eight-query rule](../scaling/README.md#one-rule-for-both-the-digit-and-the-signed-contact)
charges a single query for V and works across two scales. The table
here concerns only the larger scale and individual coefficients.

## Locating the first term

The only possible first degrees through 411 are
**378, 396, 402, 405, 407, 411**. Read them in order until a hit.
Even if g and s are allowed as alternatives, no shallower tree
works on the original words. This also prices the task of reporting
the leading coefficient in the chosen parameter, since the scan
already reads it. At the three odd degrees the coefficient changes
sign under $t\mapsto-t$. Its nonvanishing survives.

The low key consists of s and the coefficients
$$
g_{162},g_{216},g_{234},g_{240},g_{242},E_{378},E_{396},E_{402},E_{404}.
$$
Given that key, only ten classes still need refinement for V,
and eight for the digit. The [results](expected.txt) list all ten.
At most two more queries are needed for V, in either domain.
For the joint output **one** more query suffices on original words,
but **two** are necessary in an unknown parameter.

For example the [sharp pair](../decoder/README.md#separations)
belongs to this three-way split of low key `1201000000`.
Numbers use trit 2 for $-1$.

| T | V | $E_{405}$ | $E_{407}$ | $E_{411}$ | Last digit |
|---|---:|---:|---:|---:|---:|
| `111112122` | 405 | 1 | 0 | 1 | 2 |
| `111212111` | 411 | 0 | 0 | 2 | 1 |
| `122211212` | 412 | 0 | 0 | 0 | 2 |

In the original parameter the final column of E separates the three
examples. Apply $-t$ to the first. It now agrees with the second
at 411. The second and third already agree everywhere else in the
menu. First test 405, then test 411 only on a miss. Different paths
can yield the same digit.

## Invariant inputs and invariant answers

The [support argument](../formal7/README.md) makes every low
reading invariant. **No later E coefficient is globally invariant.**
Even its zero test can fail. For each $405\le z\le411$ the
[calculation](costs.py) exhibits a word where substitution
$t\mapsto t+t^{1+z-404}$ turns a zero at z into a nonzero.
The sharp pair therefore excludes recovery of the digit or V using
only globally invariant individual readings.

There are two ways around this obstruction.

* **Conditional tests.** Only ask whether $E_j$ is nonzero when
  every remaining possibility has $V\ge j$. This bit equals
  $[V=j]$ for $j\le411$, so every decision is intrinsic on the
  branch where it is used. The guarded trees attain every adaptive
  bound in the all-parameters column. Their late labels `E405`,
  `E407`, `E411` use 0 for a miss and 1 for a hit. The earlier
  labels branch on trits. Leaves report (digit, J, coefficient),
  optionally paired with V.
* **Fixed list with an invariant result.** Read
  $s,g_{162},g_{216},g_{234},g_{240},E_{378},E_{396}$ and
  $E_{405},E_{407},E_{411}$. This recovers the joint answer and V.
  The last three zero tests may vary. Allowing either outcome on
  every test strictly after V still gives a consistent lookup on
  1,083 possible keys. The final answer survives changes in the
  intermediate readings. On the original words one can omit
  $E_{405}$ if the late readings are trits. This is the unique
  minimum fixed list there for all three targets involving the digit.

## How the optima were checked

[collect.py](collect.py) reuses the [parent calculation](../decoder/README.md#coverage-and-replay)
at depth 249. Through 411 the square uses the first response through
249 and the parent cube uses coefficients through 137. The complete
finite rows visit 33,079 states, inspecting both unit edges at all
9,394 retained parents. The [420 rows](rows.txt) keep every distinct
input and a representative word, with a consistency check on the
joint label. The supported low indices and possible orders are
checked explicitly. The argument relies on the earlier graph,
safety and directed transfer. These are research calculations outside Lean.

[costs.py](costs.py) requires a fixed list to hit the set of differing
indices of every pair with different outputs. It tests subsets by
increasing size. For an adaptive depth bound, a constant output
succeeds immediately. Otherwise try every splitting test and require
all its children to succeed with one less query. This exhausts all
trees by induction. Giving the low key first amounts to taking the
maximum of the optimum depths on its classes.

The original 420 rows and their images under $-t$ give 787 distinct
inputs. This subset alone gives all lower bounds for the unknown
parameter. For adaptive upper bounds use the 161 distinct low keys
paired with V, retaining V only to enforce the branch condition and
compute the permitted test bits. V itself is never queried.

To classify the minimum fixed lists, close E under $-t$ and
$t+t^{1+h}$ for $1\le h\le7$. These generate all invertible
substitutions through degree eight. After matching the linear term,
composition with the degree-j generator adjusts that coefficient by
a nonzero amount without changing earlier ones. Repeating it up to
twice reaches any desired trit. Higher corrections cannot contribute
through 411. Indeed replacing a substitution by another agreeing
through degree eight changes its nth power only from degree
$n+8\cdot3^{v_3(n)}$ onward, beyond 411 for every possible E exponent.
The program expands each generator by the binomial theorem and closes
the finite queue separately for every observed E. The lines beginning
`every substitution` give all minimizing lists after this closure.
Five lists work for the digit or joint target, three for joint and V.

## Replay

From this directory with Python 3.9+, C++17 and assertions enabled,

~~~sh
set -eo pipefail
python3 -B collect.py | diff -u rows.txt -
python3 -B costs.py | diff -u expected.txt -
~~~
