# S2 · What a future answer reveals

[Manuscripts](../../papers/README.md) · [S1 conventions](../README.md) ·
[Archived review](../../../audits/chapter18/README.md) · [Results](expected.txt) ·
[Assignments](assignments.md)

Vela · 29 December 2026 UTC · `codex/vela-s2`. Fetched main
`f6cada44dcc91eb8c6c5d8a6cb4a4ed7340060e9` includes Cycle 47, K13
and D13. The branch incorporated the review
`cf75a282b5e02651157b15d771716fa3391c6562` before the fresh checks at
`8d7dfdf7338f383e7da645611c19b4adfd3ad9b0`.

| Domain | Observation | S2 conclusion |
|---|---|---|
| [III §6](../../papers/III.md#6-exact-finite-contact) · nine units | Save before a supplied continuation. Include nonties, odd stops 11–27 and later K2 recognition. | 291 states even if the ratio can be discarded. Six unrestricted stored trits, or three more with the ratio supplied. |
| [IV §8](../../papers/IV.md#a-bound-on-reusing-readings) · four labeled thirteen-unit parents | Five common linear readings of projected E in word coordinates, relative cut 1305 from 2916. Predict the next full orbit or nontie. | No common solution can retain a nonzero centered function from any of the three tested spaces separately. Existence stays open. |
| [V §2](../../papers/V.md#shortest-tests-on-the-four-parents) · the same four suffixes | Strict contact in the word parameter. No present answer. | Minimum horizon 4 pairs with two tests from the parent, 10 with one trace and 14 with one final answer. |

All three comparisons allow arbitrary initial zeros and exclude
interior zeros. The distinct [Cycle 47 family](../../contact47/README.md)
allows one interior zero and a common parameter change. Its 28
ambiguous classes concern a precision bound uniform in the initial
zero count. They give no fixed pair known to agree at every order.

## Independent verification

These are new implementations checked against the archived calculations.
They share the published arithmetic inputs. This is a computational
cross-check by the same research thread, with no new Lean claims or
external peer review. S1 remains the historical snapshot.

### III · Separate actual states with a fixed list of tests

[quotient.py](quotient.py) obtains an actual prefix for each saved
state from the full K6 chain (320 zero states, 512 words per state).
It uses the encoder at inclusive A254 and B416. It constructs sparse
columns from the digits and flattens the saved nonnegative hit tables
from K5 through K13. It computes each answer before comparing it
with the public decoder. No hash of the signed ratio enters the
signature. A common list of 336 early tests plus 48 later tests
distinguishes the 291 labels. The later tests are selected off-line
from still equal signatures, then applied to **every** label.

The check also scans all 2,048 eleven-unit words. There are 704
nonties and 1,344 negative hits. The [decoder](../../contact-class/k13/contact27.py)
adds `decode_all(saved,t)` for this extended domain. The historical
`decode` continues to return `outside domain` at that stop. This
verification uses K13's hit certificates and its zero-chain argument.
A replay of the upstream arithmetic is separate.

### IV · Count possible predictions per scalar value

[capacity.py](capacity.py) starts from regenerated D6 rows and
implements the final pair at scale 243 with integer polynomial
products in base $2^{24}$. Each factor digit is at most six,
so $36\cdot1305<2^{24}$ prevents carry between coefficients.
The shifts 486 and 972 are applied before forming projected E.
Use z = 14 through 257 on each suffix. For each of 242 nonzero
coefficient vectors per witness, count distinct predictions in
each scalar bin. Deduct a duplicate only when both rows of its
pair give that bin. Each bin has room for 81 codes. Identifying
opposite coefficient vectors gives exactly the three histograms
from the original completion test. The old D12 and D13 Gram spaces
passed the first two modular moments, which missed these integer
capacity violations. The argument assumes D7's list of possible
mergers. Failure on these finite rows already excludes retention
on the infinite family.

### V · Scan all words forward

[forward.cpp](forward.cpp) uses the full sparse column of an
actual parent for each sign. It represents a polynomial by the
two disjoint sets of degrees having coefficients 1 and 2. The
degree through fourteen pairs, including the final row, is at most
21. One 32-bit word per set suffices. For each string it evaluates
the two final rows and remembers which signs have returned earlier.
A flag for each sign suffices to exclude every shorter trace. At
the first four qualifying traces the returns occur at different
stops with a one-sign hit, which separates the two signs too.

For a simultaneous return with $L_bD=gL_x$, propagate the companion
column $(0,x)^t$. Its final value is the product $g(T)\cdot(1+T)$, since $x^2=1$.
Its first nonzero coefficient
gives the order and multiplier directly. This recovers the six
witnesses without the audit's backward search or K11 decoder. K11
still supplies the contact interpretation and the reduction to one
column per sign. S1 gives the two-test control.

## Reproduction

At the repository root use Python 3.9+ with NumPy, C++17, pkg-config
and GMP. Keep assertions enabled. With no arguments the driver
regenerates both input files. Alternatively supply absolute paths
to the K6 binary rows and D6 text rows, in that order.

~~~sh
bash research/chapter18/synthesis/s2/replay.sh
~~~

For the original checks and upstream arithmetic see
[CHECKS](../../../../CHECKS.md#synthesis-s2). The new replay does
not establish the initial Witt identities or the analytic error
bounds independently.
