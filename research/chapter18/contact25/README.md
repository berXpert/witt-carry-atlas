# Free tails for all nine-unit prefixes

Base `0aec704783e6d29f52bb326d5c75494f7816f732` · [Forecast](prediction.md) `06624ae` and `725d7c6` · [Seeds](seeds.txt) · [Terminal words](tails.txt)

**Research theorem under the chapter's response windows.** Take any
unprefixed nine units and append $N\ge6$ unit pairs, in word coordinates.
Among ties the largest contact ratio at $8/7$ is $1102/45927$.
For even N there are 12 maximizing words and for odd N there are 14.
These counts run over **all 512 prefixes together**. For $N\ge7$
the maximizers at $N+2$ come exactly from the ones at N by inserting
2211 immediately before the last six pairs, exchanging its digits
when those six pairs are in the opposite orientation. The lists
at 6, 7 and 8 are in the [output](tails.txt). We use no initial
zeros, interior zeros, parameter changes or other transfer entrances.

We extend the [two-seed proof](../contact24/README.md). The main
issue is that the first derivative need not start one past the scale.
The [partition](seeds.py) accounts for that variation and for all
zero-sign entries. No prefix needs a third loss in the reverse search.

## From a contender to a first loss

Use the [centered graph row](../blocks/README.md#the-row-and-its-valuation)
with shifted coordinates as in [cycle 21](../contact21/README.md#absorb-the-injections).
Write $Tg=g^3$, $D=t\,d/dt$, $d(A)=\operatorname{ord}DA$ for the
stripped first row A. At scale h the two baselines are $2h,4h$.
The seed has scale 81. At the end put $n=81\cdot3^{N-6}$,
$M=729n$. Reaching the record requires silence below offset $51n$.
The graph window extends past this offset.

Let d denote the common T valuation after pulling the row back to
the seed. A step gains one T or none. If it gains none we count
one loss. For every seed
$$
 d(A)=81+\delta,\qquad -1\le\delta\le34,\qquad d(B)>d(A).
$$
Suppose $d\le N-2$. If the primitive first constant is nonzero,
the term at $\delta3^d$ survives. Indeed $\delta$ is prime to
three, so higher powers of T cannot contribute there. The later
errors have first possible offset $27\cdot3^d$ and next at least
$45\cdot3^d$ by the [sparse squares](../blocks/README.md#endpoint-check-for-the-errors).
Neither can meet the term. Thus any contender in this range needs
zero first constant. The output also lists the possible first
linear coefficients after normalizing the second constant to one
and imposing silence at $-1,-3,-9,-27,-81$ before scaling.
These extra filters are diagnostic only.

Now suppose $d\le N-3$. For pair a,b with incoming second constant
$\beta$, put $e=b(\beta-a)$. As in the [first-loss argument](../contact22/README.md#stop-at-the-first-pair-that-loses-a-power),
until the first $e=-1$ the first constant stays zero and each pair
gains one T. Such a loss must occur because the final graph row has
nonzero first constant. Before the loss $d(A)=h+\delta$ at every
scale h. Indeed the leading multiplier on DA is a unit after removing
$t^{2h}$, and $d(B)\ge5h/3-1>h+\delta$ by the differential bound.

If i pairs precede the loss, put $h=81\cdot3^i$ and $j=d-i$.
For the stripped output X of that pair we prove below
$$
 0<u=d(X)-3h<5h/3 .
$$
Then $u3^j$ survives by the same graph argument. The second output
has derivative order at least $5h-1$, and the subsequent transported
errors can occur first at $h3^j$ then no earlier than $5h3^j/3$.
The first slot misses because $3\nmid u$. But
$u3^j<135\cdot3^{N-3}<51n$. Thus every contender loses at most twice.

## Derivative test for arbitrarily long tails

### Loss from a tie

Orient the tie by second sign one. Use the [K and W formulas](../contact22/README.md#two-quantities-at-a-tie)
with x the oriented first sign. Their derivation needs only
$d(A)=h+\delta$ and $d(B)>d(A)$ here. In the differentiated
alternating update the error after division has order at least
$3h-\delta>2h$. At a loss, $u=\delta+k$ for
$k=\operatorname{ord}K<2h$, by the leading derivative formula.
Between the last zero and the loss (or from a tied seed if no zero
occurred), every intervening nonloss pair is alternating.

Put $v=\operatorname{ord}W$. For the next oriented tie the
[recurrences](../contact22/README.md#iterate-without-a-length-cutoff)
give $W'=-W^3+O(t^{4h})$ and
$$
 K'/t^{2h}=A^3W-\frac{A^{12}K}{(A^2-F)(A^3+K)}
 \pmod {t^{2h}},\qquad F=B-A^2 .
$$
We use the following sufficient tests at entry, always checking
$0<\delta+k<5h/3$ there.

* If $v<h$ and $v<k$, then $v'=3v<k'=2h+v<3h$ and this repeats.
  If $k<h\le v$, then $k'=2h+k<3h\le v'$ and this repeats.
  When $k<v<h$, follow these order updates to the first strict
  crossing. The deficit $h-k$ stays fixed and $h-v$ triples.
  The checker excludes equality at the crossing. At all later
  scales the claimed bounds on u follow from $2h\le k'<3h$.
* If $k,v\ge h$, let r be the first **positive** offset after
  degree h in $W-K$ and l the corresponding offset in W (infinity
  if absent). Require $r<2h/3$ and $3l>r$. Through $h+r$ both
  multipliers in the formula for $K'/t^{2h}$ are constant up to
  the displayed signs, giving $x(W-K)$. Thus K' has a term at
  $3h+r$ and W' has no positive offset through r. This persists
  under repetition, whether the coefficient at offset zero cancels
  or not. In particular $3h\le k'\le3h+r$ suffices at the next
  scale. Truncating W at $2h$ suffices for both tests.

### The last zero

Write P,Q for the rows there, at scale m, $w=\operatorname{ord}Q$.
At an initial zero the checker tests $d(Q)-d(P)>w$ and
$0<\delta+w<5m/3$. It also checks the tie tests above directly
on both nonloss exits 12 and 21. At any subsequent zero $m\ge243$,
let L be the trigger difference one pair earlier. The
[zero-entry calculation](../contact22/README.md#derivatives-before-and-at-zero)
now gives
$$
 d(L)=m/3+\delta,\quad 2m/3\le w=3\operatorname{ord}L\le m+3\delta,
 \quad d(Q)-d(P)\ge\min(2m/3+w,5m/3-\delta)>w .
$$
Thus for an immediate loss the first product wins with
$u=\delta+w\le m+4\delta<5m/3$. Otherwise enter a tie at $h=3m$.

If $w<m$, the [entry formulas](../contact22/README.md#enter-from-zero)
give $k=3w$ and $v=9w-6m<k$. Only precision through $3w$ is
needed for K. After division by $t^{2m}$ the required cutoff
$3w-2m<m$ precedes both $2w$ and $d(Q)-d(P)$.
For $m=243$ and $w\ge m$ the checker instead computes both exits
directly for each possible intervening digit, using
$\operatorname{ord}L\ge81$ to select these cases.

Finally let $m\ge729,w\ge m$. Let l be the first positive offset
in Q after m. It exists and $l\le3\delta$ since the noncube term
of L at $m/3+\delta$ cubes to a term at $m+3\delta$, and equality
$\delta=0$ is impossible. In particular $3l\le306<2m/3$.
Through $h+3l$ the entry formulas become
$$
 K=xQ^3,\qquad W=Q^9/t^{6m}-xQ^3.
$$
Indeed after division in K both $2w$ and $d(Q)-d(P)$ exceed
$m+3l$. In the [Laurent expansion](../contact19/README.md#a-descent-step)
the omitted terms begin at or above $5m$. Hence $k=3w$,
$0<\delta+k<5h/3$, and $W-K$ has first positive offset $3l$ after h.
The ninth power has no term there. W also has no earlier positive
offset. This gives the second tie test and completes the reduction.

## The remaining paths and the positive comparison

The [labelled reverse calculation](tails.py) starts with each
nonzero final trigger s and graph row $(-x+sT,s+xT)$, for both
first signs x. Apply the [pair matrix](../blocks/README.md#the-row-and-its-valuation)
in reverse, discarding a third loss. At cost c the degree after
stripping is at most $1+c$, so keeping four coefficients in each
entry is exact. Record the incoming second trit, loss count and
both entries. As in [cycle 24](../contact24/README.md#count-paths-with-multiplicity)
each edge is counted once per digit pair.

At N = 6,7,8,9,10 every remaining path has exactly two losses.
The complete counters at 8 and 10 coincide, hence this holds
forever. This also excludes $d>N-2$, which was left open above.
The first-constant argument therefore applies. At each length
exactly 16 paths per x have zero first constant, **before** the
seed trit and negative equations are imposed.

For $N\ge7$ here are all 16.

1. Start with any pair a,b at second trit $a+b$ so the new trit is b.
2. Repeat $N-7$ times the pair $(-z,-z)$ at current trit z,
   changing it to $-z$.
3. Append $(1i)(21)(1j)(12)(12)(22)$ with either unit at i,j,
   exchanging both digits throughout if the incoming trit is 2.

The checker identifies this list at 7 and 8. Pulling back a further
oriented 2211 immediately before the last six pairs preserves the
complete state there for either sign and all endings. This gives
sixteen distinct paths at the next length of the same parity.
The count proves completeness. At 6 we use the direct list.

Check the seed trit and [negative sparse test](../blocks/predict.py)
for all 512 initial words. The six-pair projection reads the
remaining prefix jets through $5n+2n/3-1$ inclusive, at most 4130
for these three lengths. Its row bounds are asserted on every call.
It gives the following first hits after negative silence.

| N | Passing negative test | Largest earlier offset | Record offset | Matches |
|---:|---:|---:|---:|---:|
| 6 | 224 | 2187 | 4131 | 12 |
| 7 | 640 | 7290 | 12393 | 14 |
| 8 | 640 | 21870 | 37179 | 12 |

The histogram counts only paths still under consideration.
All matches have ij = 12 in the indicated orientation and trit 1
at the record. For N from 7 onward the [insertion certificate](../contact24/README.md#which-positive-coefficient-survives)
applies to **every** prefix satisfying negative silence. The pulled
row and injections preserve the negative comparison under scaling,
so negative failures also remain failures. All choices preserve
the comparison strictly below $459n$ after scaling by nine.
Indeed the first two correction differences vanish and the third
possible offset is $729n(2/3-1/27)=459n$. For ij = 12 equality
at that slot is preserved as well. Thus the earlier hits stay
earlier and the matches stay exact. This gives both parities by
induction. The [transfer formula](../blocks/README.md#4-complete-all-unit-censuses)
then gives the ratio stated above.

## Replay

With Python 3.9+, C++17, GMP and assertions enabled run here

~~~sh
set -eo pipefail
tmp=$(mktemp -d)
c++ -O3 -std=c++17 ../../../exploration/fast_suffix.cpp $(pkg-config --cflags --libs gmp) -o "$tmp/ghost"
python3 -B seeds.py "$tmp/ghost" | diff -u seeds.txt -
python3 -B tails.py "$tmp/ghost" | diff -u tails.txt -
(cd ../contact24 && python3 -B check.py "$tmp/ghost" | diff -u expected.txt -)
~~~

The seed file records x, the second trit, derivative offset and
order of DB, followed by the normalized negative tests.
A dash in the U1 column means no completion. The labels W, K,
cross and offset describe the respective order tests. Zero labels
indicate an initial zero sign. Re-entry columns cover the small
cases in the proof. The integer driver computes through eight
times each scale (at most 5832). Inverting the derivative unit
by precision doubling is checked by multiplication. Packed
products have coefficient bound four times their truncation
length, below the 32-bit slot size.
