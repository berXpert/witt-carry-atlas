# Joint recovery without the level

Chapter 15.5 · Cycle five · Vela coordination · `codex/vela-15-e5` ·
fetched `9c1c58f8406e6cbf00008b0c7879154bb6352c1d`.

[Roadmap](../elliptic/ROADMAP.md) · [Short widths](../width5/README.md) ·
[Long widths](tail.md) · [Census](../scan5/README.md) · [Lean](../bound5lean/README.md)

**C15.31–32 · Research theorems with finite seeds.** Two labeled
readings at one determine the entire word
$1^{2h}2\,1^{2v}b$ with $h,v\ge1$ and $b\in\{1,2\}$. The observer
needs neither $k=h+v$ nor a bound on $k$. Each word has a finite
identifying prefix. There is no fixed length that works for all words.

If the observer knows $2\le k\le K$, the minimum uniform precision
is exactly the [known-level bound at $K$](../terminal4/README.md#observable-and-cutoff).
At $K=11$ this is 179,459 aligned trits per reading. Without that
promise a word at eleven can require 336,923 trits to exclude a
competitor at twelve. The distinction matters when deciding to stop.

## Observation and proof of recovery

Use the [Cycle 3 observation model](../projective3/README.md#observation-model)
over $\mathbf F_3$. Each candidate has its own common shift and unit
on the two labeled readings $Q_-=L-R,Q_+=L+R$ in $s=x-1$. Remove the
common initial zeros. Form $H=-(Q_++Q_-)/(Q_--Q_+)=L/R$ in $z=s^2$.
Throughout, a sign attached to a **width** means digit 1 for $+$,
digit 2 for $-$. Both labeled readings enter every $H$.

For a pair of candidates write $n$ for the degree of the first
difference in $H$ and $m=6n-2$ for its Euler offset. The pair
requires exactly $2n+1$ aligned trits per reading by the
[common-unit criterion](../unitslean/README.md).

1. Different placements separate by the [placement law](../projective3/README.md#signed-contact-at-every-width),
   including the [small heads](../projective3/README.md#small-placements-and-exact-precision).
2. At equal placement and width the [sign law](../terminal4/README.md)
   separates the two digits.
3. At equal placement and different widths $v<w$ use the
   [first two widths](../width5/README.md#short-width-theorem) if $v\le2$
   and the [signed table](tail.md#signed-rule) otherwise. These give a
   finite first difference for each choice of the two digits. In particular
   the repeated sign contacts at widths five and six permit no collision.

This proves injectivity. Pairwise separation alone would leave open the
possibility that a fixed word agrees arbitrarily long with longer words.
The following finite maximum rules that out.

## Exact stopping rule without a cap

For a candidate $(h,v,b)$ take the maximum $N$ of
[the contact degrees](law.py) at the same $h$ over
$$
 1\le w\le v+3,\qquad c=1,2,\qquad (w,c)\ne(v,b).
$$
All still later comparisons give the same degree as at $w=v+3$
by the short and long tables. This maximum includes the other digit
at width $v$. It also covers different placements.

* At $h\le3$ the maximum is at least three by the short tables and
  the sign law. The small sign exception $(h,v)=(1,3)$ has a
  comparison of depth 37 for $3+$ against $4+$, and depth 5 for
  $3-$ against $2+$. From width four the sign offsets already exceed 16.
* At $h\ge4$ every sign offset exceeds the placement offset at $h$.
  For widths one and two this follows from $a>3B/2$ with $B=2\cdot3^h$.
  At three use $6B-a+2+e-E>2B$ from $a<2B$, $E\le5B/3$,
  $e\ge0$. Later offsets exceed $27B$. The placement offset is 172
  at four and below $B$ thereafter. Smaller placements separate by
  this depth since the placement degrees increase from four onwards.

Thus $2N+1$ trits suffice and a maximizing competitor forces that
length. The [decoder](recover.py) first recovers $h$, then tries the two
stops at successive widths. It tests each template through the smaller
of its required degree and the last available degree. A match at
insufficient precision implies ambiguity because a second template
agrees through that degree. A full match identifies the word.
For any finite input the search can stop at the first positive triple
start $j$ with $(A_j+2)/6$ beyond the available degree. All later stops
agree with that template through the available degree by the signed
table, and $A_j>2\cdot3^{h+j}$ tends to infinity. A common finite
precision for the infinite family is impossible since the sign
contacts themselves grow without bound.

## Two different uniform bounds

Write $B_h=2\cdot3^h$. Let $P_h$ be the offset comparing $1+$ and
$2-$ at placement $h$. The [short-width formula](../width5/README.md#short-width-theorem)
gives $52$, $154$, $538$ at $h=1,2,3$, and for $h\ge4$
$$
 P_h=a_h+7B_h+\mathbf{1}_{3\mid h}\,(3B_h/2+9\cdot3^{h/3}).
$$
In particular $7B_h<P_h<11B_h$, since $a_h<2B_h$ and the extra
when present is below $2B_h$. Thus $P_h$ strictly increases.

**The deepest unequal-width pair.** Fix $H\ge1$ and allow the smaller
width $v$ in a pair $v<w$ at the same placement to satisfy $h+v\le H+1$.
The larger width can be arbitrary. The unique largest offset is $P_H$.

* For $v=1,2$ every other type of comparison has offset at most
  $6B_h$, including the seeds. For $1+$ versus $2-$ use monotonicity.
* For $v=j$ at a triple start, $r=B_{h+j}\le3B_H$. The table gives
  at most $A\le5r/3\le5B_H$. For $v=j+1,j+2$ we have $r\le B_H$
  and even the deepest cancellation has offset $D'<7r$.

**Known cap.** Take $H=K-2$ for $K\ge3$. The maximizing pair actually
fits, since $h=K-2$ and $w=2$. Its offset $P_{K-2}<11B_{K-2}$
is strictly below the winning sign offset at $K$. For $K=3,4$
compare 66 with 100 and 198 with 214. Thereafter the winning offset
exceeds $4B_{K-1}$. Sign maxima strictly increase with level since
each is between $3B_{k-1}$ and $6B_{k-1}$. Different placements obey
the same bounds as at fixed $K$ by Cycle 3. At two there is just one
pair. Consequently the unique overall maximizer changes only the
digit at $k=K,h=K-1$. [Lean](../bound5lean/README.md#unknown-level-with-known-upper-bound)
proves this last comparison and sharp length under explicit contact
hypotheses. Deriving the contacts from words remains a research proof.

**No supplied cap.** To ask how far the observer might have to read
when the true level happens to be at most $K$, take $H=K-1$.
Now the comparison attaining $P_{K-1}$ crosses into level $K+1$.
Sign offsets for the possible inputs are below $6B_{K-1}$.
Different placements have smaller placement index at most $K-1$,
hence offset at most $\max(16,172,B_{K-1})$ for $K\ge5$, and at
most 16 earlier. Thus the worst required degree is $(P_{K-1}+2)/6$.
Only the true word $h=K-1,v=1,b=1$ needs this much.

| $K$ | Unequal widths within cap | All words within cap | No cap supplied, true $k\le K$ |
|---:|---:|---:|---:|
| 3 | 9 | 17 | 26 |
| 5 | 90 | 125 | 233 |
| 8 | 2492 | 3329 | 6245 |
| 10 | 18638 | 28370 | 66806 |
| 11 | 66806 | 89729 | 168461 |

Entries are inclusive degrees in $z$. An aligned length is twice
the degree plus one. The [full census](../scan5/results.txt) ends
at eleven. The last entry uses a competitor at twelve.

## Replay

Run the [Cycle 5 commands](../../../CHECKS.md#chapter-15-elliptic-cycle-five)
from the repository root. The [formula check](check.py) compares all
660 measured unequal-width contacts through eleven in both orientations.
The 78,400 bound comparisons through level 50 use only the formulas.
Four [predictions](predictions.txt) were committed at `2e6421e9`
before the [level-twelve comparisons](holdout.txt). These use seven
windows ending at $p+6n-2$, inclusive, with cross multiplication
through the first differing degree $n$. SHA-256 covers the raw
ascending ASCII trits without the final newline. The two $h=3$
tests share their later row. Coverage at twelve is limited to selected comparisons.

The [decoder test](recover.txt) uses all 56 words through eight with
a common shift $(h+b+k)\bmod7$ and unit $2+s+s^2$. It checks a
common degree of 6245, the exact individual threshold, and ambiguity
one trit earlier. It also checks every eligible cap through eight
at the sharp uniform length for that cap.

For an on-family pair of files holding ascending ASCII trits,
use the driver from the replay. The output is $k,h,b$ in that order.

```sh
python3 -B research/chapter15/unknown5/recover.py "$out/direct" --pair "$minus" "$plus"
```

Add `--cap K` only when an upper bound is known. Common initial zeros
are permitted and excluded from aligned lengths. The [compiled driver](../../geometry/astra/two-run-excess/replay.md)
limits the size of templates. The theorem assumes exact arithmetic,
a shared parameter, a shared shift and unit within each labeled pair,
and a word of the stated form.
