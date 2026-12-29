# D12 · Losing and restoring a matched fit

Base `f8682965edac8ab642cac62745936e7a855e812f`,
`codex/astra-18-dual12`. [Forecast](prediction.md) committed as
`3a5f28e` before replay. Lengths are exclusive.

**From the 1,068 maximal D11 requests, 2,280 of 12,816 one-slot
reductions lose feasibility.** Each loss has exactly one further
one-slot repair. It shortens the other row at the same history.
Away from the maxima another history can work. Separating the input
and output cuts explains the asymmetry and gives a general test.

## Domain

Use the six [D11](../matrix11/README.md) histories in ID order
$0^z$ followed by `2111e212211`, e = 1,2 and z = 0,1,2 within
each group. Project the first responses after 21 and 212 modulo
cubes, strip $t^{2430}$ and $t^{3888}$ and use the two rows $t,t^2$
over $R=\mathbf F_3[[u]]$, $u=t^3$. There are 378 known coefficients
per row. We fit one affine rule $Mx+c$ on the actual rows in the word
parameter, with $M_{12}(0)=0$. Each prediction must be independent
of the unspecified input coefficients. In the matched problem the
input and target have the same lengths at each history.

## Exact one- and two-step criterion

For target row r with six lengths a let $H_r(a)$ be the largest
available order of its cross coefficient, capped at 378. Compute it
by taking the largest order among [D11's 35 fits](../matrix11/README.md#row-theorem)
whose lengths dominate a, using 378 for a diagonal fit and −1 when
none works. The D11 cancellation proof gives precisely this maximum.
It cannot decrease on shortening a. Write $g(a,b)=\max_i(a_i-b_i)$.

Start at a feasible pair with a on row r and b on the other row s.
Then $g(a,b)\le H_r(a)$ and $g(b,a)\le H_s(b)$, with the fixed
filtration requirement already built into the fits. Reduce a at i
by one, writing $a'=a-e_i$. This can only help row r. Row s loses
feasibility exactly when

$$
 b_i-a_i=H_s(b).
$$

Indeed just that gap increases by one. At a loss the value on the
right is finite and below 378. The following list covers every
second positive reduction.

* Shortening a again anywhere cannot help row s.
* Shortening b at i always restores feasibility. Both gap vectors
  return to their original values and both capacities can only grow.
* For $j\ne i$, shortening b at j works exactly when
  $H_s(b-e_j)=378$ and $a_j-b_j+1\le H_r(a')$.

For the last assertion row s now needs a strictly larger order
than $H_s(b)$. If this is possible, combine the new row rule with
the old one at the reduced cut. Their cross coefficients have
different orders, so the [D11 affine cancellation](../matrix11/README.md#row-theorem)
sets that coefficient to zero. Conversely a diagonal rule satisfies
every cross requirement. The only new difficulty on row r is at j.

## Maximal and smaller requests

| Shortened row | Remain feasible | Lose feasibility | Additional repairs away from i |
|---|---:|---:|---:|
| First | 5,268 | 1,140 | 0 |
| Second | 5,268 | 1,140 | 0 |

The uniqueness has a structural reason. By D11 a maximal request
is a clipped pair of fits. In a failing row its fit must be a
triangle, since a diagonal fit cannot lose feasibility. At each
of its three triangle histories the target limit before clipping
is 378. The opposite limit is at least 80, and every triangle
cross order is at least 78 by the [D10](../matrix10/expected.txt)
and [D11](../matrix11/expected.txt) tables. Thus all three lengths
are at least 158 after clipping and at least 157 after one further
reduction. Every diagonal pair fit has at most two lengths above
88. No diagonal repair is possible there.

For a smaller example take the first two rows in this table as the
matched request. Reduce the second row at 0 to get the third line.

| Row | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|---:|
| First | 100 | 100 | 85 | 0 | 0 | 0 |
| Second | 16 | 16 | 1 | 0 | 0 | 0 |
| Reduced second | 15 | 16 | 1 | 0 | 0 | 0 |

The first row initially has capacity 84 from 012. The new gap 85
fails. Shortening the first row at 0 restores 84. Alternatively
shorten it at 2 from 85 to 84, admitting the diagonal fit on 01.
These are exactly the two repairs.

## Independent input and output lengths

Let $p_{ij}$ be the input lengths and $l_i$ the requested lengths
of one output row r. A coefficient in column j must have order at
least
$$
 d_j=\max\left(\mathbf 1_{r=1,j=2},\max_i(l_i-p_{ij})\right).
$$
This follows by varying the first missing input slot, and suffices
by multiplication of the error ideals. Even the diagonal may now
need positive order. For example on histories 01, first-row length
90 with input lengths (89,90) is feasible with both floors one.

Here is a test using determinants of size at most three. Choose
an anchor with largest $l_i$, subtract its observations, and omit
it. Denote the five remaining input difference columns by X and Z
(two columns of height five) and the target difference column by Y.
Take
$$
 C=[u^{d_1}X, u^{d_2}Z],\qquad C'=[C,Y].
$$
For either matrix W define
$$
 S(W)=\max_{I,J,\ |I|=|J|}\left(
 \sum_{i\in I} l_i-\operatorname{ord}_u\det W_{I,J}\right)
$$
including the empty minor of score zero and ignoring zero determinants.
The row is feasible **exactly if $S(C)=S(C')$**. Check both output
rows separately, using their own lengths and anchors.

Indeed anchoring eliminates the translation since it can be restored
with the anchor exact. Adjoin to W the five columns of the diagonal
matrix with entries $u^{l_i}$. Its column module has full rank.
By Smith normal form over R the quotient length is the least valuation
of a maximal minor, namely $\sum l_i-S(W)$ by expansion on the
diagonal columns. Adjoining Y enlarges the module. Equality of lengths
is equivalent to no enlargement, precisely the required congruences.
Only known jets are needed. Altering a lift changes the scaled
difference columns by elements of the diagonal module, including
the anchor error by maximality of its length.

Independently shortening an output can never hurt. Independently
shortening an input can never restore feasibility. In the example
above keeping the original inputs while shortening the output
succeeds, whereas shortening the input alone fails. A matched
reduction does both operations at once.

## Replay and scope

[Code](check.py) · [Expected output](expected.txt). From the repository root

```sh
c++ -O3 -std=c++17 exploration/fast_suffix.cpp $(pkg-config --cflags --libs gmp) -o /tmp/witt-astra-18-dual12-fast
python3 research/chapter18/duality/matrix12/check.py /tmp/witt-astra-18-dual12-fast | diff -u research/chapter18/duality/matrix12/expected.txt -
```

The replay regenerates D11 fits from integer ghosts and checks all
positive second steps after each loss. The independent minor test
agrees with D11 at the 1,068 maxima and 12,816 first steps. Direct
coefficient elimination checks 160 seeded independent row systems
and the positive nonunit example. The output uses zero-based row
indices in counters. The transition counts concern these six histories
and their maximal requests. The criteria are paper arguments with
finite checks, without new Lean claims or changes of parameter.
