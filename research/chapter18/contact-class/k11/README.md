# K11 · Exact contact through 23 units and an all-length parent law

Paper III research note · [Forecast](prediction.md) at `6727cc5` ·
[Graded transport theorem](transport.md) · [Decoder](exact.py) ·
[Mixed rotations](mixed.md) · [Transcript](results.txt)

**All 2,048 positive-count gaps in K10 close.** On the [K10
domain](../k10/README.md) allow arbitrary initial zeros. At 23
units every positive count gives the same answer as one zero.
The nine-unit decoder has **265 states retaining the signed
ratio**, with maximum fiber size nine. On the four D6 parents
the sign and K9 even class determine contact at **every** later
unit-pair stop by a polynomial formula.

These are research proofs with finite checks using the chapter
windows. Interior zeros are excluded. Keep the K1 entrance and
all stops at 13, 15, 17, 19, 21 and 23 units. At the latter
$M=177147$ and the frozen exclusive H cutoff is $15M+13122$.
Keep K2 eligibility at later stops. The all-length result on
the parents is separate from this finite decoder.

## Exact readout

From contact-class with PYTHONPATH=k11:k10:k9:k8:k7:k5 use
genuine word-coordinate responses through A254 and B416 inclusive.

~~~python
from exact import save, decode
state = save(A,B)
answer = decode(state,suffix)
~~~

Use [K8's five readings](../k8/contact.py) and the new
[lookup](keys.json). The answer is $(r/M,C,(9+r/M)/378)$
or the earlier domain messages. Use `legacy=True` for K2
recognition at 21 and 23. No offset bound message remains.

| Cost beyond signed ratio | Result |
|---|---:|
| Unrestricted stored trits | 2 |
| Individual coefficients | 10 |
| Linear forms on any minimum coordinate cover | 5 |
| Linear forms on the full cut | 4 to 5 |

[Assembly](assemble.py) now tests all 1,082 distinct full cuts
in 118 ratio fibers before identifying states. Assign the K10
zero or one label according to whether the initial count is zero
or positive, justified below. Check its old state and the new
measurement on every history. All 1,069 five-reading keys are
unambiguous. Twelve old saved states split, one into four.
Necessity follows by restriction to K10's two initial counts
and the K8 lower bounds. The maximum offset remains 12,393.

There are 6,343 projective differences requiring separation.
All nine K8 minimum supports survive. Eight displayed five-form
codes still work. On the support containing column 18 replace
the old code by the following one in [K8 notation](../k8/covers.txt).

~~~
21=1 13=3 22=9 14=27 15=67 11=81 10=189 1=132 20=237 18=115
~~~

Three K9 keys split. With the four forms held fixed, **either
A250 or A252** repairs all three and these are the only
single-coordinate repairs within the cut. Indeed exactly columns
11 and 13 meet every missed direction. All other positions
outside the 23 active columns vanish on the differences.
The [K10 rigidity theorem](../k10/README.md#rigidity-of-the-k9-kernel)
also rules out a rank-one change. Reusing K9's first scalar
leaves 1,593 directions. A bounded search assigning three-trit
images in a changed basis reached over 7,100 final-column
attempts without a certificate. This does not exclude four
forms.

## How the missing precision is recovered

K10 covered all negative answers and all zero-count answers.
It supplied either an exact positive answer or a lower bound
of 729, retaining K2 in both cases. The remaining 2,048 strings
include 688 at exactly 729. We recheck all of them, even the
eight parent cases already settled in K9.

A direct deep replay of the D7 chain is unnecessary. The K10
backward row gives a sharper bound than propagating the minimum
surplus alone. Start from K6's 319 positive states through the
fixed point. Append one pair to obtain 486 stripped coefficients
at eleven units, $m=243$. For a candidate first offset r take
$n=r+1$. To share work between histories require agreement
through stripped length $m+k$ in both components.

Here is the [precision certificate](precision.py). At each step
let e,f bound the two error orders in centered coordinates.
Initially both equal k. Assume the raw gaps through $2m/3$
exclusive. For the three steps starting at 243, 729 and 2187,
use the [K6 polynomial pair](../k6/README.md#why-degree-647-suffices-for-the-answer-check)
through centered length $h=\min(n,3m)$ with zero padding.
The difference between true and simulated centered responses
is the linear matrix N of the [transport theorem](transport.md)
applied to the input difference, plus remainders of orders
at least
$$
 u=\min(h,g+2m/3),\qquad
 v=\min(h,3e+2m,2m+g),\qquad g=\min(e,f).
$$
Indeed after subtracting the constant derivative in the
fourth power and square, a varied factor meets at least one
nonconstant factor. This gains $2m/3$. In the second row
the nonlinear square of the first tail is cubed, gaining
$2m$ over $3e$. The shifted fourth power gains $2m$ over g.
The cap includes both unknown higher terms and truncation.
From scale 6561 use only N, so the omitted terms themselves
give $u=m/3,v=m$. In each case propagate
$$
 e'=\min(3e,\ f\text{ if }qz\ne0,\ e\text{ if }1+qz\ne0,\ u),
 \qquad f'=\min(3g,v).
$$

For the final C row pulled back to just after that step, say
$(U,V)$, require $3^{\nu U}u>r$ and $3^{\nu V}v>r$, ignoring
zero components. Repeat at the initial cut with k on both
components. These inequalities suffice by expanding the final
error as the sum of the transported local remainders and the
transported initial difference. This retains cancellations
between the two rows. All tests pass with $k\le154$, within
the 243 available. We thus use the shallower complete chain
instead of extending D7 to larger ghost cuts.

The [arithmetic replay](tail.cpp) groups by 448 eleven-unit
prefixes and compares every coefficient through the predicted
first hit, including its trit. After exact deduplication it
checks 46,648 representatives and 64,054,792 coefficients.
The candidate endpoint comes from K10's one-zero answer.
Neither equality at that endpoint nor earlier vanishing is
assumed. This proves the claimed extension.

## D11 comparison

[D11](../../duality/orbit11/README.md), integrated at `2518354`,
requires at least fourteen positions for five common labeled
E readings if they exist. The [normalized joint
orbit](../../duality/review11/README.md) takes ten coordinate
readings for its 1,024 classes. The strict contact future on
the same four parents takes four states. On the six
[matched histories](../../duality/matrix11/README.md) all
contact answers agree for each common continuation stopping
at 13 through 23, checked over all six even suffix lengths.
This does not decide the matched affine extension question.
[Astra Lean](../../duality/formal11/README.md) supplies the
truncated stabilizer group and ordered normal forms. The
new contact theorems and numerical classifications remain
outside Lean.

## Reproduction

From contact-class run `bash k11/replay.sh` with Python 3.9+,
NumPy, C++17 and assertions enabled. An optional absolute
K6 row path reuses that generation. This checks the extension
against the committed K10 tables, rebuilds the lookup and
compares all transcripts. Use [K10's replay](../k10/replay.sh)
to regenerate the earlier tables independently.
