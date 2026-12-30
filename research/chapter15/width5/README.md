# Contacts from the first two widths

Astra Researcher · `codex/astra-15-width5` · fetched base
`9c1c58f8406e6cbf00008b0c7879154bb6352c1d`.

[Roadmap](../elliptic/ROADMAP.md) · [Formula and checks](check.py) ·
[Integer seeds](seeds.txt) · [Direct comparison](full.txt)

## Short-width theorem

**Research proof with finite seeds.** Fix $h\ge1$. Compare two words
$1^{2h}2\,1^{2v}b$ and $1^{2h}2\,1^{2w}c$ at widths
$v\in\{1,2\}$ and $w>v$. Write $v+$ for digit $1$ and $v-$ for
digit $2$, and likewise at $w$. A signed offset $\eta m$ means
$$
 H_{v,b}-H_{w,c}\sim\eta z^{(m+2)/6},\qquad z=s^2,\quad s=x-1,
$$
where $\eta=\pm1$, $m>0$ and $\sim$ means the same first term.
The earlier width comes first. **Every pair separates.** For $w>3$
use the entry at $3+$, regardless of the last digit.

At $h=1,2$ the [seed calculation](seeds.txt) gives

| $h$ | Earlier | $2+$ | $2-$ | $3+$ | $3-$ |
|---:|---|---:|---:|---:|---:|
| 1 | $1+$ | $-16$ | $52$ | $4$ | $-16$ |
| 1 | $1-$ | $-16$ | $34$ | $4$ | $-16$ |
| 1 | $2+$ | — | — | $4$ | $-28$ |
| 1 | $2-$ | — | — | $4$ | $-16$ |
| 2 | $1+$ | $28$ | $-154$ | $-46$ | $-46$ |
| 2 | $1-$ | $28$ | $100$ | $-46$ | $-46$ |
| 2 | $2+$ | — | — | $-28$ | $-28$ |
| 2 | $2-$ | — | — | $-46$ | $-46$ |

For $h\ge3$ take $B=2\cdot3^h$, $a=a_h$, $E$ from
[C15.16](../derivative/README.md#formula) and
$\alpha=(-1)^{\lfloor(h-1)/3\rfloor}$.
Class means $h\bmod3$. Set
$$
 e=\begin{cases}B/2+3\cdot3^{(h+1)/3}&\text{class 2},\\0&\text{otherwise},\end{cases}
 \qquad b_*=6B-a+2+e,
$$
replacing $b_*$ by 214 at $h=3$. Let $m_1$ be the
[width-one sign offset](../sign4/README.md#contact-theorem).

| Earlier | Later | Signed offset |
|---|---|---|
| $1+$ | $2-$ | The deep comparison below |
| $1-$ | $2-$ | $-\alpha m_1$ |
| $2+$ | $3-$ | $\alpha(b_*-3e)$ in class 2, $-\alpha(b_*-3e)$ otherwise |
| $2+$ | $3+$ | $-\alpha(b_*-3e-E)$ in class 1, $\alpha(b_*-3e-E)$ otherwise |
| Any remaining pair | | $-\alpha(a+B)$ |

The **deep comparison** $1+$ to $2-$ has signed offset $-538$
at $h=3$. For $h\ge4$ its order and coefficient are
$$
 m=a+7B+\begin{cases}3B/2+9\cdot3^{h/3}&\text{class 0},\\0&\text{otherwise},\end{cases}
 \qquad
 \eta=\begin{cases}-\alpha&\text{class 2},\\\alpha&\text{otherwise}.\end{cases}
$$
The offset $a+7B$ alone already fails at six, where 12682 must be
replaced by 14950. Extending the class-zero rule back to three gives
592 instead of 538.

## Comparison by logarithmic derivatives

Write $D=s\,d/ds$, $\ell(f)=Df/f$ and $J(I,K)=\ell(K)-\ell(I)$.
By the [section identity](../contacts3/README.md#prefix-theorem)
our contact is equivalent to $J(I,K)\sim\eta s^m$ for the earlier
and later Euler derivatives $I,K$. We use the exact additivity
$J(I,K)+J(K,N)=J(I,N)$ and $\ell(f^3)=0$. In particular contacts
of different orders combine by taking the earlier nonzero term.

Assume $h\ge5$ for the symbolic restart. Use
$[n]=O(s^{nB})$ with exclusive cutoffs. Take $X,Y,x,y$ from the
[first two stops](../sign4/README.md#through-the-zero) and put
$$
 I=U_1^+=Dx,\quad R=y+x^2,\quad
 F=\frac{Dy-(x-x^2)I}{x^2 I},\quad d=Dy/I-x=x^2(F-1).
$$
Then $o(x)=6B$, $I\sim\alpha s^{a+7B}$, $F=1+[3]$,
$d=[15]$, $DR=Id$. The
[third-pair argument](../terminal4/third.md#differentiating-the-error)
gives $\ell(F)\sim A^3D\lambda$, where $A,\lambda$ are the
[prefix inputs](../sign4/README.md#input-from-the-prefix-calculation).
In particular $o(DF)=b_*<(5+1/18)B$, and the trit of $DF$ is
$-\alpha$ in class 0 and $\alpha$ otherwise.


## Why the negative second stop is late

By the [second pair kernels](../sign4/README.md#second-stopping-pair),
$$
 \frac{U_2^-}{I}
 = x^3-x^4+(x^2-R)(x+d)+[30]
 = -x^3-xR+x^4(F+1)+[30].
$$
Indeed $-y-y^2=x^2-R+[24]$. Divide by $-x^3$, a cube, before
differentiating. The quotient $L=1+R/x^2-x(F+1)+[12]$ is a unit
with constant 1. Since $DR=Id$ and $d/x^2=F-1$, the two occurrences
of $IF$ cancel, giving
$$
 DL=I(1+R/x^3)-x\,DF+[12].                                    \tag{1}
$$
Thus $J(I,U_2^-)=\ell(L)$ has the same head as (1).
In classes 1 and 2 the factor $1+R/x^3$ starts with $+1,-1$
respectively by [the restart](../projective3/transport.md#the-three-pairs)
and (6) of C15.16. The second term costs $6B+b_*>10B$,
whereas $a+7B<9B$.

In class 0, $R/x^3$ starts with $-1$. We need the next term.
Write $r=B/2$ and $d_0=3^{h/3}$. On the [initial run](../derivative/README.md#the-initial-negative-run),
$$
 W+A^2\sim -s^{5r+3d_0}.
$$
In fact the high even row at $h-2$ has order $5r/9+d_0$.
Its residual cubes and then the absolute excess $3d_0$ persists
under multiplication of the head by the fifth power of the odd row.
This uses the [repeated pair calculation](../derivative/README.md#a-repeated-pair-calculation)
and the [negated signs](../contacts3/README.md#all-ones-rows).
Thus $Y+X^3\sim A^4(W+A^2)$ by $Y=W^3+A^4W+[7]$,
$X^3=-A^6+[9]$. This has order $13B/2+3d_0$ and coefficient $-1$.
Since $R=Y^3+[21]$ and $x^3=X^9+[24]$, it follows that
$$
 1+R/x^3\sim s^{3B/2+9d_0}.
$$
Here $9d_0\le r/9$ as $h\ge6$, so the numerator survives below $21B$.

The [prefix bound](../elliptic/recovery.md#six-disjoint-ranges)
$a\le3r+19+5r/13$ follows by summing a geometric progression with
ratio $1/27$. Hence
$2a+9d_0\le6r+38+10r/13+r/9<7r$ for $r\ge729$.
This gives $a+17B/2+9d_0<6B+b_*$, and $6B+b_*<12B$.
In particular the $I$ term leads with coefficient $\alpha$.
This proves the deep comparison.

## From the positive second stop

Use $C=U_2^+/(x^3 Dy)$ in the
[third-pair expansions](../terminal4/third.md#reading-the-two-signs).
They give $C=R/x^3-F+[6]$, $DC\sim-DF$, and, writing $Z_2=X_2$,
$$
 \frac{U_3^-}{Z_2^2 x^6 Dy}=1+[6],\qquad
 \frac{U_3^+}{Z_2^2 x^6 Dy}=-(C+1)+[6],\qquad
 Z_2=x^3+[27].
$$
Here $o(C)=3e$, $o(C+1)=E$. Their leading trits are

| Class | $C$ | $C+1$ | $DF$ |
|---|---:|---:|---:|
| 0 | $+1$ | $-1$ | $-\alpha$ |
| 1 | $-1$ | $+1$ | $\alpha$ |
| 2 | $+1$ | $+1$ | $\alpha$ |

For class 2 the head of $C$ comes from $(Y-X^3)^3/x^3$.
In (6) of C15.16, $Y-X^3\sim A^4(W-A^2)$ has coefficient $-1$
by the [prefix signs](../contacts3/README.md#all-ones-rows), as does $x$.
In the other classes $C+1$ starts with $R/x^3$ and $F-1=[3]$.

Divide both displays by the corresponding expression for $U_2^+$.
The factor $Z_2^2x^3$ has logarithmic derivative $[9]$.
The two error margins are $6B$ and $6B-E$ in the quotients. Both
exceed the respective targets $b_*-3e$ and $b_*-3e-E$. Hence
$$
 J(U_2^+,U_3^-)\sim\frac{DF}{C},\qquad
 J(U_2^+,U_3^+)\sim\frac{DF}{C(C+1)} .
$$
The second formula uses the difference of two logarithmic derivatives
before taking a head. This avoids a possible cancellation from
subtracting equal-order approximations.

## Combining the contacts

The [same-width calculations](../sign4/README.md#contact-theorem)
give signed offsets $\alpha m_1$ and $\alpha(a+B)$ from $+$ to $-$
at widths one and two. For $h\ge5$ the relevant comparisons satisfy
$$
 a+B<m_1<6B<a+7B,\qquad a+B<b_*-3e-E\le b_*-3e<6B .
$$
Indeed $3B/2<a<7B/4$ and $2e+E\le5B/3$, with at most one
of $e,E$ nonzero. Where they occur $a<19B/12$, so
$5B-2a+2-2e-E>0$.

By additivity, moving from $1+$ to $2+$ via $2-$ gives
$-\alpha(a+B)$, since the first step is the deep comparison.
Changing the earlier digit contributes $-\alpha m_1$, which is
later than $a+B$ but earlier than the deep comparison. Thus only
the comparison to $2-$ changes head. Passing from $2+$ to $3\pm$
also preserves the $a+B$ head. Starting at $2-$ gives the same head
by first changing to $2+$. Together with the small checks below,
this proves all entries up to width three.

## All later widths

For every $h\ge1$, $J(U_3^+,U_w^\pm)$ has order greater than $6B$
whenever $w>3$. To see this use the
[triple calculation](../terminal4/tail.md#transfer-at-each-position).
At the first start its parameter $t=18B-E+m_3$ exceeds $14B$
since $E\le4B$ and the third sign offset $m_3$ is positive. At a
triple start the internal transition $G$ costs more than $t$, and
the alternative final transition differs by a term of order
$p-2r>r$ with $r\ge27B$. In that triple's original scale, the next
two internal transitions have orders $t_2=2r+t$ and $t_3>t_2$.
Changing the final digit there adds a term of order $t_2$.
The next start increases $t$ by $23r-3\delta>0$. Sum the
transitions with their signs. Such a sum cannot have order below the
least individual order, even in case of cancellation.
Every earlier comparison to $3+$ ends by $6B$, including the seeds.
This proves the replacement by $3+$ for any later stop.

## Reproduction and scope

The [integer seeds](seeds.txt) use all six words per $h$ for
$1\le h\le4$. Each input cap is the first noncube order plus the
greatest proposed offset of any tested pair using that word. The
first six data columns list these inclusive caps in the indicated
order, with maximum 14744. Each subsequent column gives a measured
signed offset with widths first, then digits. For example `12+-`
uses $1+$ followed by $2-$. The [checker](check.py) verifies the
proposed [first exponents](../recheck/README.md#changing-the-last-sign)
and uses the [cross products](../contacts3/check.py) to find the
first discrepancy. No earlier difference is permitted. The separate
[direct run](full.txt) repeats these rows and extends through $h=7$
with maximum cap 398036. Those additional rows are outside the proof.
The symbolic contact formulas rely on C15.16 and the previous
research arguments. They have no Lean certificate.

Run from the repository root in Python 3 with assertions enabled.
The integer check uses the [ghost calculation](../derivative/check.py)
and takes longer than the compiled replay.

```sh
set -eu
d=research/chapter15/width5
out=$(mktemp -d)
python3 -B "$d/check.py" > "$out/seeds.txt"
diff -u "$d/seeds.txt" "$out/seeds.txt"
```

For the separate direct replay with C++17, GMP and pkg-config, run

```sh
set -eu
d=research/chapter15/width5
out=$(mktemp -d)
c++ -O3 -std=c++17 research/geometry/astra/two-run-excess/direct.cpp \
  $(pkg-config --cflags --libs gmp) -o "$out/direct"
python3 -B "$d/check.py" --driver "$out/direct" > "$out/full.txt"
diff -u "$d/full.txt" "$out/full.txt"
```
