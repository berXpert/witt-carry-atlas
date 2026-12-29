# D10 · The two response cuts are independently sharp

Base `e18d176a9795d5b173f2e6bf485c0738c338355a` ·
[Forecast](prediction.md) `32c7550` · [Output](expected.txt)

**The responses alone suffice.** On the four [D6](../orbit6/README.md)
thirteen-unit suffixes w with arbitrary initial zero count z, predict
the full fifteen-unit joint orbit or nontie for any supplied pair.
By [D7](../review7/README.md) the required information is exactly
$(w,q_{256}(z))$, with 1,024 states. Take one common parameter
of either orientation for the two responses. No word coordinates,
external sign labels or D6 orbit are supplied.

Write $A=t^{1458}a$ and $B=t^{2916}b$. Apply substitution to the
absolute series before stripping. All cuts are exclusive.

| Measured responses | Least a cut | Least b cut | Absolute A,B cuts |
|---|---:|---:|---|
| Both raw | 1456 | 1942 | 2914, 4858 |
| A raw, B modulo cubes | 1457 | 1943 | 2915, 4859 |
| A modulo cubes, B raw | 1457 | 1943 | 2915, 4859 |
| Both modulo cubes | 1457 | 1943 | 2915, 4859 |

Each row is a rectangle. Both bounds must hold and there is no
tradeoff, even if the longer observation can grow arbitrarily.
The same minima hold with the independent D6 orbit and labels
supplied as in [D9](../orbit9/README.md#how-much-more-of-the-raw-parent-is-needed).
An independent orbit does not require the same substitution to
match that extra measurement.

## Projected upper bound and class counts

The replay uses D9's raw reconstruction from the D6 complete state
through degree 1943. It checks all four suffixes at z from 0 to
967. Equality of the last state with its zero child covers later
counts. The projected heads are at absolute 2240 and 4184, hence
at offsets 782 and 1268. Their ordered trits are (1,2) on the
first two suffixes and (2,1) on the other two in D6 order.

Write n for the smaller of the two widths from these heads including
the head itself. Normalize A and apply [D5 stabilizer elimination](../orbit5/README.md#4-an-exact-stabilizer-calculation)
to B. In the 676-term calculation every resulting vector has first
nonzero odd slot 135 with value 2. Reversal negates this slot and
fixes the heads. It therefore adds no identifications among these
inputs at any width, since shorter prefixes without an odd term are
already fixed. Elimination respects prefixes by triangularity.

The [check](verify.py) groups histories by **only** the two head
trits and the canonical B prefix. At n = 675 and 676 there are
exactly 1,024 classes, each with one required answer. Thus this
projected orbit realizes the minimal predictive partition. At
n = 674 there are 1,016 classes. The only conflicts are, for
each w separately, the groups
$$
 \{248,249\},\qquad \{256,257,\ldots,967\}.
$$
In the second group z = 256 must be distinguished from the rest.
These are precisely D9's two tests, now without its preliminary
grouping by the labeled parent.

The transcript lists every jump in projected class count for
$1\le n\le676$. For example widths 1, 145, 189 and 675 give
2, 4, 48 and 1,024 classes. Sort the complete keys and count
adjacent boundaries where the prefixes first differ. This also
works for unequal cuts with both heads retained. After matching
the common width, the coefficient of degree d in the parameter
unit first affects the remaining longer projected jet at relative
position d from its head, with nonzero multiplier from that head.
Cube destinations impose no condition. Thus an alignment can
always extend on the longer projected side.

## Raw upper bound

Raw agreement implies projected agreement, so only the eight groups
above remain at n = 674. The nonzero odd coefficient excludes a
reversed alignment there. We reuse the [D9 early exclusion and
determinant](../orbit9/README.md#why-the-cube-slot-resolves-the-last-ties),
checking their hypotheses on the groups without using any supplied
orbit. For 248 versus 249 take $d_0=506$, and for 256 versus every
larger representative take $d_0=522$. The two raw histories agree
through positions strictly before $d_0$ from each head.
D9's finite test through a cut of 790 excludes an initial change
of order one in the parameter unit. The unique earliest motion of
A excludes orders 2 through $d_0-1$.

Consequently write the parameter as $t(1+t^{d_0}u)$. Up to the
tested widths, each matching equation is $J u=D$, where J is the
Euler derivative from the noncube head, and D is target minus
source from position $d_0$ past the head. This follows because
all earlier cube terms stay fixed and quadratic changes occur
outside the comparison. Both J series are units. The determinant
$D_A J_B-D_B J_A$ first differs at index 151 in both tests.
That is position 657 or 673 from the heads, respectively. Both
are retained at n = 674, proving the raw upper bound. The
projected upper bound already works for either mixed case.

## Independent lower bounds

Use 256 and 257 zeros before the same w. Their D6 labels and orbit
agree, but their next responses require different answers. Solving
either matching equation by triangular division gives a common
match through position 672. The other equation fails at 673.
The replay constructs both divisions for every w. The two absolute
degrees at position 673 are 2913 and 4857, both divisible by three.

* With two raw jets and the shorter width at most 673, solve for
  the longer jet. The discrepancy on the other side lies outside
  its cut.
* When at least one jet is projected, align both through 672.
  At position 673 satisfy the raw constraint if present. A
  projected observation discards that position. If the shorter
  width is at most 674 there are no more simultaneous constraints.

To extend the one remaining side arbitrarily, at each $d\ge674$
vary the degree-d coefficient of the parameter unit. In A an
earlier cube term can first change no earlier than $1458+9d$,
strictly beyond $2240+d$. In B the constant of b gives
$2916+729d$ and other earlier terms give at least $2916+486+3d$,
both beyond $4184+d$. These bounds use the verified supports on
the witness histories. Thus the noncube head supplies a unit
multiplier even at a cube destination, which suffices for raw
extension. The substitutions remain tangent throughout.

## Replay

Run `bash replay.sh` here with C++17, GMP, pkg-config, Python 3
and NumPy. A complete D6 data file may instead be supplied by
absolute path. These are finite checks and research arguments.
The reduction to initial-zero representatives and the child
answer labels use D6–D9. No interior zeros or new word lengths
are included.
