# Distinct probes for one known erasure

[Model, search and reproduction](README.md) · [Construction](bounds.py) · [Prefix tables](bounds.txt)

**Research theorem.** Let $p$ be prime and $m=n-1\ge1$. Keep all the
[15.1 probes](../../../lean/WittCarryAtlas/Geometry/Reconstruction.lean).
There is a predetermined set of **distinct** degrees, including those probes,
which survives any one known erasure and has size at most

$$
\begin{cases}
2m-1 & p=2,\ m\ge3,\\
2m   & p=3,\\
2m+1 & p\ge5.
\end{cases}
$$

For $p\ge5$ at most $2m$ suffice except possibly when $m$ is a multiple
of $p$ or $n-i$ is a multiple of $p^2$ for some $2\le i<p$, $i<n$.
The two shorter binary lengths admit no such distinct set, even after
discarding all the original probes. The small-prime proof uses a finite
calculation. The argument for $p\ge5$ is algebraic.

**Later refinement.** The [three-digit prefix argument](../minima/ternary.md)
gives $2m-1$ ternary readings retaining every pivot for $m\ge3$, and $2m-2$
with replacement on the stated levels. The two-digit construction below
remains the one implemented by `bounds.py`.

## Reversed ghosts

Let $l=p-1$, $D_i=p^n-p^i-l(n-i)$. For first disagreement at $i$,
15.1 guarantees a difference at $D_i$. It suffices to force one further
difference. All offsets below are **subtracted** from a pivot, in the
ordinary $t$ coordinate. No linear combination is queried.

For integral output coordinate $X_j$ including its own digit, write
$F_j=z^{p^j-1}X_j(1/z)$ at $j>0$. Then $F_j(0)=-1$ and the input
ghost $C_j$ is constant in $t$. Over the rationals the ghost gives
$$
F_j=\frac{1-(1+z)^{p^j}}{p^j z}+\frac{C_j}{p^j}z^{p^j-1}
 -\sum_{h=1}^{j-1}\frac{z^{p^h-1}}{p^h}F_{j-h}^{p^h}. \tag{1}
$$
Use integral lifts until divisions have been resolved. If two integral
series agree modulo $p$ in a fixed window, their $p^h$-th powers agree
modulo $p^{h+1}$ there by successive binomial expansion.

For a first difference at $i$, put $b_j=p^i-1+l(j-i)$ and
$E_j=z^{-b_j}(F_j(w)-F_j(v))$, setting $E_j=0$ before $i$.
The [integral argument](../review/reconstruction.md) applies also at
intermediate slots. $E_i$ is the digit difference and $E_j(0)$ is a unit
modulo $p$. In particular $[z^s]E_n$ reads the difference at $D_i-s$.

Subtract (1). The input term has relative displacement $p^j-1-b_j$.
An age $h$ with $j-h\ge i$ starts at
$\lambda_h=p^h-1-lh$. Its linear part is
$$
-z^{\lambda_h}F_{j-h}(v)^{p^h-1}E_{j-h}. \tag{2}
$$
The multiplier $p^h$ cancels the denominator. A nonlinear term has
displacement at least $\lambda_h+b_{j-h}$. Terms outside a window are
discarded by degree **before** reduction. We use (2) only where those
nonlinear terms and the direct input have been excluded.

## Binary and ternary prefixes

Handle the first $t$ slots together. The parameters below are for
[`certificate`](bounds.py). Width $L$ retains offsets $0,\ldots,L-1$
from $D_1$. The last column counts additional degrees, before treating
the remaining slots.

| $p$ | $t$ | $L=D_1-D_{t+1}$ | Pivot offsets | Ages retained | State return | Extra degrees |
|---|---|---|---|---|---|---|
| 2 | 4 | 26 | 0, 1, 4, 11 | 1 through 4 | 32 steps | at most 3 |
| 3 | 2 | 20 | 0, 4 | 1 through 2 | 54 steps | at most 2 |

For $m\ge t$ zero-extend each prefix. A different continuation affects
only offsets at least $L$ by 15.1. When $m=t$, the same width ends at
degree one (use $D_n=0$). Compare the $p^t$ rows against the zero word.
Their pivot readings are bijective by 15.1. Test additional columns only
on pairs differing at one pivot. A difference on one of the additional
columns is necessary and sufficient for distance at least two on this
prefix code. The table search checks every such pair, trying tuples by
size and then lexicographically.

**Why the finite table suffices.** At level $j$, use $b_j=jl$ for *all*
these differences, including those whose first unequal slot is later.
The resulting $E_j$ may start with zeros. Compute levels $t+1$ through
32 from integral ghosts. The unshifted endpoint $p^j$ in the checker
requires degrees through $32l+L$ inclusive. At $j\ge33$ the input term
is out of range. The omitted nonlinear terms start at least at
$\lambda_h+(j-h)l\ge L$ for retained ages. All higher ages have
$\lambda_h\ge L$. Thus (2) alone advances the window.

Let $H$ be the last retained age. The checker verifies that $F_j$ agrees
modulo $(p,z^L)$ for all prefixes and $32-H\le j\le32$. This persists
by comparing (1) at $j$ and $j-1$, starting at 33. Old powers agree to
the required precision by the lift observation above. For $1\le d\le L$
the direct coefficient, up to sign, is
$\prod_{a=1}^{d-1}(1-p^j/a)/d$. The difference of the two direct terms
has valuation at least $j-1-2\lfloor\log_p L\rfloor>0$. The input
terms vanish in the window. Hence the transition is fixed.

The state is the entire ordered tuple of prefix differences for the
last $H$ levels. The script checks exact return to the state at 32
after the displayed number of steps, including all lags. It finds
backups for every initial and intervening level. In [bounds.txt](bounds.txt)
a numeric row is $p,n$ followed by offsets from $D_1$. For $n>32$ use
$33+((n-33)\bmod\text{period})$. The return proves coverage without any
claim of minimal period.

## Slots after the prefix

The checker also verifies the shorter windows of $F_j$ starting at
$j=t+1$. They hold for arbitrary tails since a change after the prefix
cannot affect a relative degree below $p^{t+1}-1$. For $j>32$ use the
stability just proved. For each $i>t$ the nonlinear terms are outside
these windows since $b_i=p^i-1$. The smallest direct displacement for
$j>i$ is $l(p^i-1)$. Put $r=n-i$.

**Binary.** Through degree three $F=1+z^2+z^3$. Divide out the initial
digit difference and write $T_s=E_{i+s}/E_i$. Then $T_0=1$,
$T_1=F$ and $T_s=F T_{s-1}+zF^3 T_{s-2}\pmod{z^4}$ for $s\ge2$.
The low-to-high strings for $s=1,\ldots,6$ are
`1011`, `1101`, `1011`, `1111`, `1001`, `1100`.
Direct substitution gives $(T_7,T_8)=(T_3,T_4)$. Thus offset 1
works at even $r$ and offset 3 at odd $r$.

**Ternary.** Through degree four $F=2+2z+2z^3+2z^4$.
Put $T_s=E_{i+s}/((-1)^s E_i)$. Ages one and two give
$T_r=F^{2r}-(r-1)z^4\bmod z^5$ by induction.
Use offset 1 if $3\nmid r$, offset 3 if $3\mid r$ but $9\nmid r$,
and offset 4 otherwise. In the second case use Frobenius on $F^2$.
In the third the age-two term survives alone.

Each such slot adds one distinct degree strictly above $D_{i+1}$.
The prefix and later windows are disjoint. This gives $m+3+(m-4)$
and $m+2+(m-2)$ probes respectively. For the uncovered lengths use
the [complete finite checks](finite.txt). Binary length three adds
degrees 2 and 5, and ternary length one adds degree 3.

## Primes at least five

Write $G_j=-F_j$, $B=l^2$. Thus $G_j(0)=1$. Use the following
offsets in order of precedence.

| Condition | Offsets below $D_i$ |
|---|---|
| $p\nmid r$ | 1 |
| $p\mid r$, $i=1$ | $l,l+2$ |
| $p\mid r$, $i\ge2$, $p^2\nmid r$ | $p$ |
| $p^2\mid r$, $2\le i<p$ | $il,il+2$ |
| $p^2\mid r$, $i\ge p$ | $B$ |

The first case follows directly from reflection under $t\mapsto-1-t$.
The coefficient at $D_i-1$ in the difference is $D_i/2$ times the
leading coefficient, with $D_i\equiv r\bmod p$.

### Initial coefficients and stabilization

Use $a=w_1$, $H=G_1$ with first digit zero. Then $G_1=H-a z^l$,
$H=1-z/2+z^2/3+\cdots$ of degree $l-1$. Through degree $B+2$ the
only old term in the equation for $G_j$ at $j\ge2$ is
$-z^l G_{j-1}^p/p$. Input terms are out of range.
At degree $d-1$ the direct term is
$$
\frac{(-1)^{d-1}}d\prod_{s=1}^{d-1}(1-p^j/s).
$$
For $j\ge3$ the difference from $(-1)^{d-1}/d$ has valuation at
least $j-2$ since $d\le B+3<p^2$. Compare differences before reduction.

For $j=2$, through degree $l$ the result is $H$. At degree $l$,
the direct $1/p$ cancels the constant of $G_1^p/p$ up to a multiple of
$p$. At degrees $p,p+1$ the direct residues are $-1,1/2$. The subtracted
terms from $H^p/p$ are $-1/2,1/3-1/8$, respectively. Hence
$$
G_2=H-z^p/2+7z^{p+1}/24+O(z^{p+2}).
$$

Compare $G_2-G_3$ through $2l+2$. The only direct difference surviving
is $+z^{2p-1}/2$. Indeed $d=p$ loses one factor of $p$ but no
denominator in the product is divisible by $p$. At $d=2p$ the factor
$s=p$ gives a product difference $-p\bmod p^2$. All other $d$ are
units. In the old term, linearization in $G_1-G_2$ suffices since
$3l>2l+2$. It gives
$$
G_2-G_3=z^{2l}(a H^l+z^2/24)+O(z^{2l+3}).
$$
In detail the remaining bracket after $aH^l$ is
$z/2-H^l(z/2-7z^2/24)=z^2/24\bmod z^3$.

For $j\ge3$, each successive difference gains $l$ degrees up to the
cutoff, by lift stability and the factor $z^l$. Thus $G=G_p$ is stable
through $B+2$ for a fixed word, since $pl>B+2$. All rows from 2 on
agree through $l+2$. For $2\le i\le l$, iterating the linear term
$-z^lG^l$ gives
$$
G_i-G=z^{il}(-G^l)^{i-2}(a G^l+z^2/24)+O(z^{il+3}). \tag{3}
$$
Only three coefficients after removing $z^{il}$ are needed. Higher
powers of each difference and the next successive difference fall
outside them.

### The first slot

Suppose $p\mid r$ and $i=1$. Keep through $l+2<B$. The direct input
and age two cannot enter. Only the first step can be nonlinear since
$b_2=2l>l+2$. For first letters $a,b$ the divided power difference
at this step, normalized to constant 1, is
$H^l-l(a+b)z^l H^{l-1}/2$ in this window, by binomial expansion.
The later steps multiply by $G^l$ each. Thus
$$
\frac{E_n}{(-1)^r E_i}
=G^{lr}(H/G)^l\big(1-l(a+b)z^l/(2H)\big)\pmod{z^{l+3}}.
$$
Since $p\mid r$, $G^{lr}$ has only powers divisible by $p$.
Also $(H/G)^l=G/H$ in this window by Frobenius because $H-G$ starts
at degree $p$. The coefficient at $l$ detects $a+b\ne0$. If $a+b=0$,
the coefficient at $l+2=p+1$ is $7/24-1/4=1/24\ne0$.

### All later slots

For $i\ge2$ work through $B+2$. Direct and nonlinear terms are
absent by $b_i\ge p^2-1>B+2$ and $l(p^i-1)>B+2$.
A path of age-one steps gives $\prod_{j=i}^{n-1}G_j^l$ after sign
normalization. At most one step can have age two, costing $B$, and
there are $r-1$ possible positions. Such a path only needs two more
degrees, where all rows agree with $G$. Its exponent of $G$ is
$(r-2)l+p^2-1=rl+B$. Thus
$$
\frac{E_n}{(-1)^rE_i}=\prod_{j=i}^{n-1}G_j^l
 -(r-1)z^B G^{rl+B}\pmod{z^{B+3}}.
$$
If $p\mid r$ but $p^2\nmid r$, the product agrees with $G^{rl}$
through degree $p$ by (3). The coefficient there is $lr/p$ times
$-1/2$, nonzero.

Now suppose $p^2\mid r$. Then $G^{rl}=1$ through $B+2$.
For $i\ge p$ the coefficient at $B$ is 1. For $2\le i\le l$ only
the first factor can deviate through degree $il+2$. Subtract 1 and
remove $z^{il}$. By (3) the next three coefficients are those of
$$
-G^{-1}(-G^l)^{i-2}(aG^l+z^2/24)+\mathbf 1_{i=l}G^B\pmod{z^3}.
$$
For $i<l$ the constant detects $a\ne0$, otherwise degree two survives.
For $i=l$, the constant is $1-a$. When $a=1$ the two powers of $G$
cancel through degree two because $(l-1)l-1\equiv B\bmod p$, leaving
$-z^2/24$. Thus the two listed offsets always suffice.

The gaps $D_i-D_{i+1}=l(p^i-1)$ exceed all offsets used at $i$,
including with $D_n=0$. At most one index among $1,\ldots,l$ has
$p\mid n-i$. Only that index can need a second extra reading.
This proves the size bound.
