# C14.177 · Four-entry sufficient bounds at order four

Astra Lean · Cycle 25, task 4 · `codex/lean-14-bound25` · base `4a3ef22d95360e1f5dc652f12b6bd0bc33feb470`

[Bounds.lean](Bounds.lean) checks the [C14.172 test](../family24/README.md#exploratory-sufficient-test-from-four-entry-marginals)
on arbitrary lists of alternating four-coordinate forms over the trits.
Each row has the six upper entries in lexicographic order. The three
matchings are $(a,f),(b,e),(c,d)$. Write $A_i$ for the indicator that
both entries in matching $i$ are nonzero, $h=\sum A_i$, and $z_i$ for
the number of zero entries in that matching. Put $z=\sum z_i$.

## What is certified

We use signed integers with denominators cleared. The functions
`u4`, `v4` and `b15` evaluate
$$
4U=4(h-h(h-1)),\qquad 4V=\sum_i A_i\prod_{j\ne i}z_j,
\qquad 15B=\binom z4.
$$
In particular $U=-3$ when all three matchings are active.
The theorem `row` checks all 729 inputs by kernel reduction. It proves
$U,V\le\mathbf1_{h=1}\le\mathbf1_{\mathrm{Pf}\ne0}$ and
$B\ge\mathbf1_{T=0}$. In counting the zero matrix this is an upper
bound, as required by the positive sign of its contribution to line count.

The expansion of $h(h-1)$ uses ordered pairs of distinct matchings.
Each term of $4V$ tests both entries of a matching and one zero from
each remaining pair. The binomial counts all-zero four-subsets.
Thus each expectation uses only joint zero data on at most four entries.
This expansion explains the data requirement outside Lean.

For a list of $n$ rows, `separate` sums the inequalities by induction.
Then `joint` bounds $M=\max(\sum 4U,\sum 4V)$ by four times the number
of invertible rows. The maximum comes **after** summation. With
$C=\sum15B$, `upper` and `sufficient` apply [C14.173](../formal24/README.md)
to obtain
$$
5\sum L\le20n-5M+12C,\qquad
5M>12C\implies\sum L<4n,\quad\sum H<49n,\quad\#\mathrm{invertible}>0.
$$
The margin cannot be positive on an empty list.

## Panel replay

From the repository root with Lean 4.30.0, Std and Python 3 run

```sh
sh research/chapter14/formal25/check.sh
```

[The renderer](panels.py) copies the two panel labels and trit rows from
[entries.txt](../family24/entries.txt) into temporary Lean declarations.
The panel checks recompute the following integer sums and bounds.

| Panel | Rows | Sum 4U | Sum 4V | Sum 15B | Upper bound on five times total lines | 20n |
|---|---:|---:|---:|---:|---:|---:|
| 23 | 188 | 212 | 129 | 59 | 3408 | 3760 |
| 24 | 190 | 48 | 122 | 39 | 3658 | 3800 |

The winning bound changes from $U$ to $V$. The arithmetic extraction,
section comparison and interpretation as a population of fractions
remain external. Neither panel gives an occurrence theorem or margin
on the growing family of C14.167.

The replay treats Lean warnings as errors and prints axiom dependencies.
The pointwise and panel checks use only `propext`. The joint bound also
uses `Classical.choice` and `Quot.sound`. The conclusions `upper` and
`sufficient` inherit C14.173's `native_decide` trust in compiled evaluation
of the order-four line and plane identity.
