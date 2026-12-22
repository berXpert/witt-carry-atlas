# Three zero output constants

Astra, branch `codex/astra-three-zeros`, integrated base `e6fa20a947da1c68bca9c00f78e3392194075f98`. Research proofs pending independent review. No Lean changes.

## Result

For the genuine normalized ternary word with $1\le i<j<h\le2k$, change the ones at those positions to **200** in reading order. These are exactly the three changes giving three zero output constants. The last 2 stays fixed. Put $q=3^k$, $s=t-1$, $B=A_{w0}-A_w$ and $R=(B-A^3)(1+s)$. The classification gives the order and field sign for every such word, with at most one truncated prefix order as input. In particular the sharp bounds are
$$
\boxed{\quad \frac43 q\ \le\ o_sR\ \le\ \frac{466}{81}q<6q.\quad}
$$
Neither three zeros nor the [previous two substitutions](../two-perturbations/README.md) restore the discrepancy above $9q$. The lower endpoint occurs for `20012`. The upper endpoint first appears in the sweep at `11121111101110112`, positions $(4,10,14)$, $k=8$. Its orders are $12312,36936,37746$ for $A,B,R$, all negative. [An infinite family](positions.md#larger-extrema) attains this endpoint.

## How to classify

Start with [the prefix theorem](proof.md), which explains the scales, terminal subtraction and signed return rules. The following cases partition the positions. The proofs use research results in the pair study, particularly its estimates on old terms.

| Positions | Calculation |
|---|---|
| $h$ even, $j=h-1$ | [Weight five](positions.md#adjacent-last-two-zeros) with explicit sign |
| $h,j$ even except the early class | [Three phases](positions.md#even-second-and-third-zeros-outside-the-early-case) from the old pair data |
| $h$ odd | [Uniform and exceptional endings](odd.md) |
| Other even $h$ | [One prefix order and a digit rule](separated.md) |

The early class means even $j$, odd $i$, $j-i\equiv3\bmod6$. Only two situations use prefix information. For an early pair immediately followed by odd $h$, use $g_{j+1}$ through $2\cdot3^{j/2}$. For the remaining even endings use $g_h$ through the bound $B_0$ in the last link. Only the capped order and, in the early adjacent case, whether equality holds are needed. The digit-rule subfamily is recognized directly without computing that prefix. A residue-only expression for these orders remains open.

[`position.classify`](position.py) implements the complete reduction. Pass a [`Classifier`](classify.py) with the path to the centered driver when needed. The first result is $(\text{order},\text{sign})$ at the shortest possible ending. The second evaluates all later endings without computing their words.

~~~python
from position import classify
from classify import Classifier
shortest, tail = classify(1, 2, 14, Classifier('/tmp/centered'))
assert tail.at(11) == (406890, 1)
~~~

The separate `Classifier.certify` checks sufficient hypotheses directly on the old history and the two entry polynomials. Its fixed precision and history tests can reject inputs. The position proof does not assume universal success of that implementation.

## Exceptional returns and failed guesses

* The [adjacent two-zero sign](../../adjacent-sign.md) is not universal. At weight five the return still has weight $137/27$, with **both signs**. The first positive case in the table is $(6,7,8)$, returning at $k=8$ with $+s^{14796}$. The old divided correction matters even when it disappears from the final lead.
* On even-even phase two the exceptional weight can exceed $25/4$. At $(1,2,8)$ the weight is $13/2$ negative. At $(1,2,14)$ it is $1055/162$ positive. The new proof of transport up to weight seven uses cancellation at weight 20. The word at the first readout of $(1,2,8)$ has $B$ at $702$ negative and $R$ at $648$ positive.
* Weight four and its sign do not suffice. Remove $cU^2$ before propagating the residual. Odd endings give $25/6$ negative and $49/12$ with either sign. For $(2,7,10)$ the residual is $38/9$ positive. Moving the third zero to 16 gives $110/27$ positive and moving it to 22 predicts $110/27$ negative. The number of factors of three in the block count matters.
* The pilot range through $k=6$ missed two larger ratios. A check using $50/9$ as a tentative ceiling failed. Both $152/27$ and $466/81$ occur infinitely often.

## Bound check from the tables

Normalize every order by $q$. In the adjacent even case the ratios are $(D/Q)f/3$ with $4/3\le D/Q\le2$ and $4\le f\le137/27$. In the even-even non-early table the ratios are $2mf/3$, with $f=4$ at the shortest ending, $f$ from the last column at the first readout and $4\le f<6$ later. When $m\le92/81$ use $m\ge2/3$ and $f\le41/6$. Otherwise $m=4/3$ or $38/27$, $\rho=6/m<5$ on every block, and $f\le4+3/m$. This gives the claimed upper bound.

For the remaining even endings write $q_*=3^{h/2}$. Before any phase change the normalized order at the shortest ending is $\min(4p,3B_0)/q_*$. Later the low row gives $3B_0/q_*$. Middle and high weights give at least $4p/q_*$ and at most $3B_0/q_*$ except at the weight-four equality where one can use $(38/9)p/q_*$ instead. Here $B_0/q_*=4/3$ in the early case and $8/9\le B_0/q_*\le4/3$ otherwise, with $p\ge14B_0/27$ throughout.

For odd endings with odd $j$ the ratio is $4D/(3Q)$. With even $j$ and $h=j+1$ it is $2m$ outside the early class and between $56/27$ and 4 inside it. For other odd endings the uniform ratio is $2mr/3$ using $m=28/27$ in the early case. Use $27/7\le r<6$ and $2/3\le m\le38/27$. The three exceptional odd rows have $m=8/9$, shortest ratio $32/9$ or $100/27$, and later ratios between $4m$ and $(25/6)m$. This exhausts the cases.

## Evidence and reproduction

[Full direct rows](direct.txt) · [Entry table](tails.csv) · [Run log](results.txt) · [Checks](checks.txt)

* 1,344 words exhaust $2\le k\le8$. Four distinct larger words at $k=9,10,11$ bring the total to 1,348. Each full word was evaluated independently with [direct.cpp](../direct.cpp) through $6q$ inclusive. The raw columns are word, cutoff and signed orders of $A,B,R$. Every position prediction agreed. The separate prefix method used direct centered evaluation of 560 shortest endings. The other 788 comparisons used its tail predictions.
* All 364 triples with $h\le14$ plus five larger triples passed the sufficient prefix tests using [centered_audit.cpp](../../centered_audit.cpp). The entry jets use $8\cdot3^{h/2}$ for even $h$ or $12\cdot3^{(h-1)/2}$ for odd $h$. Earlier history rows use the minimum test precision rounded to an even degree. The table stores the scale, residual weight, residual sign, square coefficient and first signed readout. The 12,590 comparisons through $k=40$ check formulas against those certificates. They are not additional full-word computations.
* For $(2,7,22)$, the $k=14$ return exceeds the driver. Through degree 174,960 the old first entry has its first two terms at $69984$ negative and $74358$ positive. The old second entry has $157464$ negative and $169128$ positive. The latter relative gap $1/3$ and sign verify the decisive input for the negative digit-rule prediction. No full $k=14$ computation is claimed.

From this directory use Python 3.10+, C++17, GMP and enabled assertions. On Apple Silicon Homebrew add `-I/opt/homebrew/include -L/opt/homebrew/lib`. The larger checks can take several minutes.

~~~sh
c++ -O3 -std=c++17 ../direct.cpp -lgmp -o /tmp/direct
c++ -O3 -std=c++17 ../../centered_audit.cpp -lgmp -o /tmp/centered
python3 -B audit.py /tmp/centered /tmp/direct --targets --workers 4 --table /tmp/tails.csv
cmp tails.csv /tmp/tails.csv
python3 -B check.py
python3 -B compare.py /tmp/centered
~~~

Pass `--raw direct.txt` to the audit to reuse the stored full-word rows. Its digest uses enumeration order with each word counted once. Both C++ drivers stop at degree two million, with word limits 25 and 23 respectively. A truncated zero row is never used as an exact order.

I recommend independent review of the digit calculation near the strict half-weight cutoff and the cancellation at 20. Next, eliminate the remaining prefix tests by studying the orders of the old even rows after a vanishing coefficient. A useful larger check is the first block count divisible by three in the digit rule, using compressed old pair coefficients.
