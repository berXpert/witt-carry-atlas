# Cycle 39 · The second-input boundary at 57 units

Base `b07326cf07698c62ecdac07ba757fba690ab5d31` · [Prediction](prediction.md) ·
[Extension](next.md) · [Second square](edge.md) · [Guard](guard.md)

Of the [640 words](../cost38/residual.txt) reaching twice the
cutoff, 448 now resolve on every outstanding start. This leaves
[192 prefixes](pending.txt). Of these, 128 remain silent only
without leading zeros and 64 remain silent at every start.
These are local computations in the [inherited derivative
comparison](../cost38/README.md#local-derivative-comparison).
The inclusive endpoint **118055546249062 remains a lower bound**.

| Input | Tested | At $2K$ | At $7K/3$ | Still silent |
|---|---:|---:|---:|---:|
| No initial zeros | 640 | 384 | 64 | 192 |
| 402 positive representatives | 205824 | 180096 | 0 | 25728 |
| Total | 206464 | 180480 | 64 | 25920 |

## Local correction

Write X,Y for the two stripped midpoint arrays at a given input
stage, indexed from its midpoint $n/2$ with first baseline n.
Use the [cycle 30 error convention](../cost30/README.md#corrections-through-twice-the-first-cutoff).
For digits a,b put $z=B_0-a$, $\ell=A_0$,
$U=B-aA^2$ and $T=Y+a\ell X$. Let $u_j,t_j$ be the sparse
coefficients of A,U at $(1-3^{-j})n/2$. Treat fractional array
indices as zero.

The first two errors have natural scales $m_x=n/6,m_y=n/2$.
At $2m_x+d$ in the first error and $2m_y+d$ in the second
respectively, for $0\le d<5m_x/9$ or $0\le d<5m_y/9$, use
$$
 b(t_1 T_d+za u_1 X_d),\qquad
 a u_1 X_{d/3}+bz T_d .
$$
At $d=m_x/3$ or $m_y/3$ respectively add
$$
 -b(t_2^2+za u_2^2),\qquad -a u_2^2-bza u_1^2.
$$
To see this, the two relevant squares now start their reading
at $5n/6$. Among products of two positive entries, one slot-one
factor leaves a midpoint coefficient with the displayed offset.
The two slot-two factors meet at $8n/9$. The next combination,
slots two and three, has degree $4n/9+13n/27=25n/27$,
the excluded endpoint. The cross factor is $2=-1$.
For the cubed square divide offsets by three. In the shifted
fourth power of U only the constant of the cube contributes
since its first positive term has degree at least n. The other
factor is read at $n/2+d$, which reaches the extra square
$-a u_1^2$ at $d=n/6$ and excludes the next cross term at
$d=5n/18$. This gives the second adjustment. The shifted fourth
power of A in the first reading remains linear below n.
The [auxiliary bounds](../delay15/README.md#uniform-auxiliary-window)
keep the next first and second response terms outside the
respective absolute degrees $5n,9n$ used as exclusive bounds.

## Dilation and the exposed coefficients

For these paths $K=729\cdot3^h$, with h six or seven. Read
$$
 2K+3^{h-1}j,\qquad 0\le j<990.
$$
Recompute the dilation polynomials x,y on the two inputs at
row 15 and retain every intermediate route tied at K.
[The check](next.py) verifies the following complete list.
Stage one goes from row 15 to 17 and stage two from 17 to 19.

| h | Tied errors | Local increments d |
|---:|---|---|
| 6 | first at stage one | $j/3$ |
| 7 | first and second at stage one, first at stage two | $j/3,j,j$ |

Other nonlinear routes and later dilations of these errors
start at least at $3K$. The smallest dilation in use is at
least $3^{h-1}$, so no intermediate positions are omitted.
For the stage-two term apply the [linear pair map](../cost28/README.md#precision-after-composition)
once to X,Y. Its first output has an additional term at
$j=729$, namely $-b(t_1^2+za u_1^2)$ with stage-one digits
and slots. The next correction starts at 1215. This extra term
is included in the stage-two cross product. Thus all corrections
to the displayed linear expressions in the new window occur at
$j=729$. Calculations use sign-normalized digits and convert the
nonlinear constants back by the same sign.

The direct input orders are $h+1,h$. On the leading two routes
the first array can be needed through $486+109=595$, the
second through $1458+329=1787$. In the notation of the
[conservative guard](../cost33/README.md#conservative-replay)
the unknown row-13 entry at $729+t$ first enters at offsets
t and $3t$. The joint multiplier vanishes by the
[explicit test](boundary.py)
$$
 (1+qz)x_{h+1}+y_h=0
$$
where q ends the row-15 word. There are no earlier routes.
Products of an unknown with a positive slot begin at least
at $1059+486>729+595$. The shifted fourth power in the second
output uses U through $1787-729=1058$. For the additional
correction readings, after summing coefficients, the first
array never occurs with denominator one on the j lattice.
Thus it is needed only through 329 there. The second array
through 989 also uses no unknown coefficient. At $j=990$
these conservative guarantees need to be checked anew.

## Evidence and limits

[Input reduction](inputs.py) uses the degree-814 records with
the corrected shifts. Its output arrays must be used together,
since entries filled beyond the guarantees need not be correct
individually. [At twice K](boundary.txt) the columns give positive
start, previous recurrence flag, h, trit, count. The [extended
table](next.txt) inserts j before the trit, with −1 for silence.
The [list](pending.txt) gives the actual 43-unit word, orientation,
K, silence on the unprefixed input and number of silent positive
representatives.

[Independent row-15 ghosts](ghost.py) compute all twenty unprefixed
inputs through absolute degree 12722, using the [scaled integer
method](../ghost33/README.md). The block bound
$12723(3^{18}-1)^2<2^{96}$ still holds.
[The audit](audit.py) compares all 990 combined trits on all
640 unprefixed paths. It reconstructs the list across all 403
representatives. The two input calculations share the downstream
correction law. The comparison does not independently verify
higher-stage errors by direct ghosts.

The largest position tested lies below $3K\le4782969$, inside
the local cap $3^{20}$ at depth zero. No derivative budget from
cycle 38 is increased. The [alternating controls](../delay15/README.md)
still give necessity. Neither silence on this interval nor
passing the plus filter supplies sufficiency. A sharpness proof
needs later readings on the 192 words and a full upstream ledger.

## Replay

Use Python 3.9+, C++17, GMP with C++ headers and pkg-config.
Reuse the cycle 38 rows or generate them as below.

~~~sh
set -eo pipefail
d=$(mktemp -d)
python3 -B ../scale13/rows.py "$d/rows"
python3 -B inputs.py "$d/rows" >"$d/data"
python3 -B ghost.py >"$d/ghost"
python3 -B boundary.py "$d/data" | diff -u boundary.txt -
python3 -B next.py "$d/data" | diff -u next.txt -
python3 -B audit.py "$d/ghost" "$d/data" | diff -u pending.txt -
~~~
