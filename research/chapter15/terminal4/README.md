# Joint recovery of placement and terminal digit

Chapter 15.5 · Cycle four · Vela coordination · `codex/vela-15-e4` ·
fetched `dddff140bba64685f691a06e3f4489a0c937a0a3`.

[Roadmap](../elliptic/ROADMAP.md) · [First two stops](../sign4/README.md) ·
[Third stop](third.md) · [Long tail](tail.md) · [Decoder](recover.py)

**C15.28 · Research proof with finite seeds.** At every fixed $k\ge2$,
the two labeled supersingular readings at one determine **both**
$h$ and $b$ in $1^{2h}2\,1^{2v}b$, $v=k-h\ge1$, $h\ge1$, $b=1,2$.
The unique pair that agrees longest consists of the two terminal choices
at $h=k-1$. Its contact gives the exact minimum length of a consecutive
prefix for the entire family.

## Observable and cutoff

Use the [same coordinate and model labels](../projective3/README.md#observation-model)
as in cycle three. In $s=x-1$, the two readings are $L-R,L+R$.
Align their common head and form $H=L/R$ in $z=s^2$. The unknown
shift and unit must act on both readings together. Each word may have
its own shift and unit. The **digit** signs in $H_+,H_-$ below mean
$b=1,2$ respectively. Each $H$ uses **both** model labels.

Write $a=a_h$ as in [C15.16](../derivative/README.md#formula),
$B=2\cdot3^h$, and $e=B/2+3\cdot3^{(h+1)/3}$ if
$h\equiv2\bmod3$, zero otherwise. For the maximum put $h=k-1$.
The last required degree in $H$ is $n=(m+2)/6$ with

| $h=k-1$ | $m$ |
|---|---:|
| $1,2,3$ | $34,100,214$ respectively |
| $h\ge4$, $h\equiv1\bmod3$ | $a+3B$ |
| $h\ge5$, $h\equiv0,2\bmod3$ | $6B-a+2+e$ |

Thus the observer needs **$2n+1$ trits of each reading** after alignment,
through relative degree $2n$ inclusive. Initial zeros are excluded.
The [Lean criterion](../unitslean/README.md) proves this conversion
and the lower bound for a given first difference. The contact values
and their derivation from ghosts remain research arguments.

| Level | Depth for placement | Depth for both | Aligned trits per reading for both |
|---:|---:|---:|---:|
| 9 | 656 | 10901 | 21803 |
| 10 | 1046 | 28370 | 56741 |
| 11 | 2126 | 89729 | 179459 |
| 12 | 17558 | 294131 | 588263 |
| 13 | 28370 | 766442 | 1532885 |

These are formula values. A complete two-digit census ends at eleven.
The [new tests at twelve](holdout.txt) cover two placements.

## Proof of the unique maximum

At the same placement the signed difference always starts with
$\eta z^{(m+2)/6}$ for $\eta\in\{1,-1\}$. Use the
[first and second formulas](../sign4/README.md#contact-theorem)
for $v=1,2$, the [third calculation](third.md) for $v=3$ and the
[triple rule](tail.md#triple-rule) thereafter. In particular the
second and third stops **within each later triple** have the same
contact, including its trit. The [executable recurrence](law.py)
implements these cases. No equality of entire ratios is used to
propagate a first term.

For $k\ge5$ write $r=2\cdot3^{k-1}$, so the scale at width $v$
is $B=r/3^{v-1}$. Compare offsets $6n-2$.

* At width one the offset is strictly greater than $4r$ by the
  displayed formula and $3r/2<a<7r/4$.
* At width two the offset is $a+B<3B=r$ by the first two stops.
  At width three it is at most $6B=2r/3$, including the seeds.
* For $v\ge4$ let $j$ start the triple containing the stop, with
  scale $R=B3^j$. At $v=j+1$ the offset is $p-2R\le5R/3$ and
  $R=r$. At $v=j+2,j+3$ it is $2R+t<3R$ and $R\le r/3$.
* For **different** placements, the [cycle three cutoff](../projective3/README.md#small-placements-and-exact-precision)
  at five gives offset 16. At six the offset is 172. Both are smaller
  than $4r$. For $k\ge7$ it is less than $2\cdot3^{k-2}=r/3$.

For $k=2,3,4$ the width-one offsets $34,100,214$ beat every
other available sign offset ($16$ at three, $28,4$ at four)
and the smaller placement depths. This proves uniqueness and joint
recovery. Necessity at the stated length follows since one fewer
aligned trit leaves the extremal readings equivalent under a common
unit. Sufficiency follows by separation of every pair.

## Executable recovery

[recover.py](recover.py) first uses the cycle three placement decoder.
Its last possible reference test is at $c_{k-1}$ when $k\ge5$.
That test fits the joint bound, since its offset is 172 at $h=4$
and less than $2\cdot3^h$ thereafter. The first three heads fit at
smaller levels. Once $h$ is known, compare the observed coefficient
at the sign contact with that of the digit-2 template. Equality
selects digit 2, and the predicted nonzero difference selects digit 1.

The program assumes a word in this family. It requires the level and
two files of equally many ASCII trits in increasing $s$-degree, in
model order minus then plus. Their common initial zeros may be present.
The [driver limits](../../geometry/astra/two-run-excess/replay.md)
apply to generating templates. The proof has no such cap.

## Replay

From the repository root, with Python 3 assertions enabled, C++17,
GMP and pkg-config, run

```sh
set -eu
d=research/chapter15/terminal4
out=$(mktemp -d)
c++ -O3 -std=c++17 research/geometry/astra/two-run-excess/direct.cpp \
  $(pkg-config --cflags --libs gmp) -o "$out/direct"
python3 -B "$d/law.py" > "$out/predictions.txt"
diff -u "$d/predictions.txt" "$out/predictions.txt"
python3 -B "$d/check.py"
python3 -B "$d/check.py" --driver "$out/direct" > "$out/seeds.txt"
diff -u "$d/seeds.txt" "$out/seeds.txt"
python3 -B "$d/recover.py" "$out/direct" > "$out/recover.txt"
diff -u "$d/recover.txt" "$out/recover.txt"
```

The [four seed rows](seeds.txt) give inclusive caps for $Y_2$,
both third derivatives' input rows, and $Y_3$. The two output rows
end at the proposed first Euler exponent plus the relative offset.
The program checks both leading orders, all preceding trits of the
cross product, and the heads needed for the tail. Add `--compare`
to the driver check for a slower integer ghost replay of all 16 rows.
The [decoder tests](recover.txt) use all 56 inputs through eight,
the exact joint length, a common shift $k\bmod4$ and unit $2+s+s^2$.
They also check that the last pair ties one degree earlier.
To use the decoder on files, run
`python3 -B "$d/recover.py" "$out/direct" --level "$k" --pair "$minus" "$plus"`.

The archived comparison checks the [36 earlier sign changes](../ratio3/full.txt)
and the [19 new ones](../joint4/full.txt), then evaluates the formula
on 4,950 placements through level 100. Only the first 55 are census
comparisons. The [predictions](predictions.txt) at `6e2e7a20` were
frozen before testing $h=1,11$ at twelve. The other ten placements at twelve
were not measured for both digits. The [holdout scan](holdout.py)
uses the cap $p_\pm+6n-2$ on each side, checks the leading positions
and compares both cross products through quotient index $n-1$.
Each 32-bit slot is bounded by $4n$. SHA-256 covers the ASCII trits
without the final newline. Reuse the shell variables above.

```sh
python3 -B "$d/holdout.py" --driver "$out/direct" > "$out/holdout.txt"
diff -u "$d/holdout.txt" "$out/holdout.txt"
```

Use `--save DIRECTORY` with an empty directory to keep raw windows,
then `--raw DIRECTORY` in place of the driver option to recheck them.
