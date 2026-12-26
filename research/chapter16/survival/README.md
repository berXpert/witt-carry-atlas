# How a delayed child creates a late word collision

Base `70c90196bcab9ca19b97bb03bb2783074d078355`. Written argument and
[replay](check.py). Consider the [word test](../truncate/README.md)
reading all coefficients from degree two through an inclusive endpoint.
Let L denote the first degree separating two words.

**Every pair requiring the maximum endpoint at lengths nine and ten
comes from two seven-digit prefixes.** They are 2111122 and 2111222.
In each case append 1, then compare the two opposite signs. They first
differ at 290. Appending the same sign on both sides moves separation
to 452. Appending two copies of the same sign moves it to 870. These
are collisions of words, not differences of their child-order labels.

## The three orders

Use the [transfer notation](../transfer/README.md) over the ternary
field. At w let A have order d, B order $2d$, and let the delayed
sign c give $X=A(wc)$ of order $2d<m<3d$. Suppose
$W_0(w)\ge6d$, $W_1(w)\ge9d$, $W_2(w)\ge18d$.
Compare $y_+=wc1$ and $y_-=wc2$. For either sign a,

| Common continuation of both y | L |
|---|---:|
| Empty | $2m$ |
| a | $2m+3d$ |
| aa | $6m$ |

Indeed $Y=B(wc)$ has order $3d$ by the first ghost comparison and
the [unit formulas](../../../lean/WittCarryAtlas/Ternary/UnitResponse.lean).
At wc the first window reaches $9d$, so $C(wc)=X^3+O(9d)$.
Write $P_\pm=A(y_\pm)=Y\mp X^2$ and $Q_\pm=B(y_\pm)$.
Both P have order $3d$, and the unit update gives
$Q_\pm=X^3+O(\min(9d,4m))$, of order $3m$.
The exact sibling difference of Q is a sum of signed terms
$X^8,X^4,X^2Y^2$, hence has order $4m$. The difference of P has
order $2m$ and their sum has order $3d$. Thus the difference of
$Q_\pm-aP_\pm^2$ has order $2m+3d<4m$.

At y the first window reaches $\min(18d,21d,9m)=18d$. Both
ghost-two cutoffs also reach $18d$. By the repeated-sign identity
the response after aa, through degree $6m$, is
$$
P^3-P^2Q+P^5-aQ^2.
$$
Here the unused terms have order above $6m$. The difference of
the cubic terms has order $6m$ by Frobenius. The other differences
have lower bounds $\min(6d+4m,3d+5m)$, $12d+2m$, and $7m$,
all strictly larger. This proves the table. Repetition matters.
For a followed by its opposite the difference of the added square
terms has order $9d+2m$ and dominates if $4m>9d$.

## Infinite lower bounds

The [second horizon family](../horizon/README.md) on the negative
side supplies words of length $9+2k$ with $d=162\cdot3^k$ and
$m=432\cdot3^k+1$. They are zero-free and have the required windows
by the [odd-length bounds](../states/README.md). Consequently the
worst word endpoints are at least

$$
864\cdot3^k+2,\quad 1350\cdot3^k+2,\quad 2592\cdot3^k+6
$$

at lengths $11+2k,12+2k,13+2k$ respectively. At the third length
the repeated-sign bound exceeds the next direct sibling bound by
four. This arithmetic difference comes from tripling the additive
one in m before doubling. No upper bound follows from this argument.

## Checks through ten

The [output](results.txt) lists length, cases tested, maximum in
the constructed family, maximum among all words, and count of
maximizing unordered pairs. The replay tests all eligible zero-free
seeds at lengths five and seven and the displayed continuations
through length ten. At seven and eight the constructed bounds 90
and 144 fall three degrees short of the maxima. All maximizing
pairs at lengths seven through ten are zero-free. At nine and ten
the constructed pairs exhaust the maxima, with no uniqueness claim
about their continuation to larger lengths.

Run `python3 research/chapter16/survival/check.py /tmp` with the
[archived census format](../ancestry/README.md) atlas1 through
atlas10 in /tmp. The script builds the same generator as the
truncation study. It checks the first differing degree for each
predicted pair. Sorting by coefficient vectors makes a maximally
agreeing pair adjacent. Grouping by all coefficients strictly before
the maximum then recovers every pair attaining it.
