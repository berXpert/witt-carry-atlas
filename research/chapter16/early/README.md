# How early can paired A readings identify first-failure ancestors?

Base `94dd9270a0558b475373962fcfa8e431b7ed8221`. Retrospective analysis
of the [cycle-six census](../predict/results.txt), with no new forecasts.
A first failure means the signed orders fail reversal and no strict prefix
on the same path has failed. There are 2, 5, 12 and 28 such pairs at
lengths 7, 9, 11 and 13 respectively. Final-digit replacement can relate
different paths. No test for novelty under that operation is intended.

## Target and measurements

At length n take every prefix starting 122, the orientation containing all
observed failures. For a fixed later length t, mark a prefix positive when
**some** continuation of exactly t−n digits is a first failure. Include
all other prefixes as negative controls, even if an ancestor already failed.
No suffix is given. A positive prefix does not tell us which branch to take.

As in [latent](../latent/README.md), measure the leading degrees d,D of
A on the prefix and its negative. Read the aligned responses P,Q in the
parameter x = −t − t² of that note. One offset j costs one paired reading
of P at d+j and Q at D+j. The depth pair is always supplied. The classifier
is a lookup of the positive keys, fitted separately at each n and t.

## First failures at length 13

Depth extras count negatives sharing a depth pair with any positive.
Singletons count positive prefixes whose fitted key occurs once in the
whole population, for the displayed schedule. Each schedule minimizes
cardinality inside its first sufficient consecutive window starting at
offset zero. The final listed offset is the window endpoint.

| n | Steps ahead | Prefixes | Positive | Depth extras | Paired offsets | Singletons |
|---:|---:|---:|---:|---:|---|---:|
|4|9|3|2|0|none|2|
|5|8|9|4|1|6,9|2|
|6|7|27|7|3|0,6|3|
|7|6|81|8|14|18,36,39|8|
|8|5|243|12|39|0,29,36|12|
|9|4|729|18|236|54,93,117|16|
|10|3|2187|22|458|0,54,87,90|14|
|11|2|6561|28|1376|216,234,249,261|10|
|12|1|19683|28|3870|0,216,257,270,276|18|

The depth pair separates the three possibilities nine steps ahead. Eight
steps ahead, two extra readings suffice. Yet four positive prefixes at
length five have 26,244 possible length-13 completions in total. Only 28
of those completions are first failures. Even one step ahead only 28 of
84 possible completions of positive prefixes are first failures.

## Memorization controls

At every prefix length tested, **every ancestor of the six first failures
containing zero has a singleton key** for the displayed schedule. Omitting
that prefix from the positive dictionary leaves no other positive key
to identify it. The strong in-sample separation therefore offers no
evidence of transfer to those six cases. At n=11, 5,696 of 6,561 prefixes
are singletons regardless of label. This diagnostic depends on the chosen
optimal schedule.

For another control freeze the fitted length-11 target dictionary and
apply it to the length-13 target at the *same prefix length*. The paired
dictionary necessarily recognizes exactly the old set because the input
population and features have not changed. Its performance equals literal
prefix reuse. The depth-only dictionary also admits depth-matched negatives.

| n | Depth only TP / FP / FN | Paired TP / FP / FN |
|---:|---|---|
|5|3 / 1 / 1|3 / 0 / 1|
|6|6 / 2 / 1|6 / 0 / 1|
|7|8 / 14 / 0|7 / 0 / 1|
|8|11 / 18 / 1|9 / 0 / 3|
|9|16 / 92 / 2|12 / 0 / 6|
|10|14 / 94 / 8|10 / 2 / 12|

At n=10 the length-11 fit had zero positive singleton keys, but still
misses 12 of 22 positives when the target changes. This comparison uses
known labels throughout. It is separate from the [frozen algebraic
forecast](../predict/README.md).

## Replay

The [scanner](early.cpp) extends the earlier prefix scanner to lengths
4–12 and relative precision 405 inclusive. It computes A without child
observations. The [script](check.py) rechecks first-failure flags from
the earlier failure list. For each opposite-label pair with equal depths,
record offsets where the paired readings differ. The maximum first
difference gives the earliest endpoint. In that window any separating
schedule must hit each difference set. Remove redundant supersets and
branch over all choices in one unhit set at a time with increasing
cardinality. Recheck every returned schedule against all negatives.
No minimum beyond that window is asserted.

Run from the repository root with C++17, GMP and Python 3.10+.

```sh
D=research/chapter16/early
T=$(mktemp -d)
c++ -O3 -std=c++17 "$D/early.cpp" -lgmp -o "$T/early"
for n in 4 5 6 7 8 9 10 11 12; do "$T/early" "$n" > "$T/p$n"; done
python3 "$D/check.py" "$T" > "$T/results.txt"
diff -u "$D/results.txt" "$T/results.txt"
```

[Output](results.txt) gives n, target length, population, positives,
depth extras, endpoint (−1 for depths alone), offsets, positive singletons
and total singletons. Reuse rows give n, dictionary, TP, FP and FN.
