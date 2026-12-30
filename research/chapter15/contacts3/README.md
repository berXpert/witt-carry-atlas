# First difference between adjacent prefixes

Astra Researcher · `codex/astra-15-contact` · fetched base
`047be55ce10169cf1ab13f80f8565568ffd3112d`.

[Forecast](../census13/contact-forecast.md) · [C15.16](../derivative/README.md) ·
[Checker](check.py) · [Results](results.txt)

## Prefix theorem

**Research proof for $h\ge5$.** Work over $\mathbf F_3$ in $s=x-1$.
Write $D=s\,d/ds$, $o=\operatorname{ord}_s$, and for nonzero series set
$$
 J(I,K)=\frac{DK}{K}-\frac{DI}{I}=\frac{D(K/I)}{K/I}.
$$
Take $r=3^h$, $a=a_h$ from C15.16. Use $U_0(h)$ of that proof,
the Euler derivative of the variation just after the zero and the
first following positive slot, **before** the terminal pairs.
In particular its word is $1^{2h}21$. Then
$$
 J(U_0(h),U_0(h+1))\sim (-1)^h s^{m_h},\qquad
 m_h=\begin{cases}
 a-4r/3&h\equiv1\pmod3,\\
 4r-a+2&h\equiv0,2\pmod3 .
 \end{cases}                                                    \tag{1}
$$
Throughout, $\sim$ means equality of first terms. We have $0<m_h<2r$.

For the application to C15.24 one also needs the transfer from $U_0$
to the terminal reading with any positive number of pairs. Agreement
of logarithmic derivatives modulo $s^{2r}$ suffices on each side.
This note handles the prefix, independently of that transfer.
The first application of (1) is at $h=5$. The smaller comparison
$h=4$ needs separate treatment.

To relate (1) to the question, an Euler derivative of an even series
with first exponent $p\equiv4\bmod6$ has the form
$I=s^p P(s^6)(1-s^4 f(s^6))$, with $f=Q/P$ in the
[gap notation](../gap/README.md#what-passes-through-a-step).
For $K$ of the same form with ratio $g$, direct differentiation gives
$$
 J(I,K)=\frac{s^4(f-g)}{(1-s^4 f)(1-s^4 g)}.
$$
Consequently the order $m$ of $J$ and its leading trit give order
$(m+2)/6$ and the **same** trit for $H_I-H_K=z(f(z)-g(z))$, $z=s^2$.
Here $f,g$ on the right of the first display are evaluated at $s^6$.
Multiplication of either derivative by a nonzero cube is invisible to $J$.

## All-ones rows

Use the original signs, **without** negating the negative run of C15.16.
At index $j$ write $A_j,W_j$ for the variations at coordinates $2j+1,2j+2$
in the continued all-ones word. Suppress the index $j=h$ and use a
subscript $-$ for $h-1$. Set
$$
 U=DA,\quad V=DW,\quad N=U_{h+1},\qquad B=V/U,\qquad C=N/U.
$$
Here $B$ denotes a ratio, replacing the scale $2r$ called $B$ in C15.16.
We will propagate
$$
 F=J(U,V),\qquad G=J(U,N),\qquad T=J(N,V)=F-G.
$$

Recall $o(A)=2r$, $o(U)=a$, $o(V)=a+2r$ and
$a=a_-+2r+e$. In the following table $d$ is a local power of three,
and $\operatorname{lc}$ denotes the leading coefficient.

| $h\bmod3$ | $d$ | $e$ | $o(W)$ | $\operatorname{lc}(W)$ | $o(C)$ |
|---|---:|---:|---:|---:|---:|
| 0 | $3^{h/3}$ | $r/3+3d$ | $4r$ | $-1$ | $6r$ |
| 1 | $3^{(h+2)/3}$ | $0$ | $5r+d$ | $-1$ | $6r$ |
| 2 | $3^{(h+1)/3}$ | $0$ | $4r$ | $+1$ | $7r+3d$ |

These orders follow from the [initial negative run](../derivative/README.md#the-initial-negative-run).
For the signs, in the negated variables of C15.16 the odd row starts
at $+s^{2r}$ at $h=4$ and this head cubes at each step. The high
even row starts at $+s^{414}$ there. In the repeated pair calculation
the residual starting with this high row first cubes, then its head
is multiplied twice by the fifth power of the current odd head.
Thus the high row always has coefficient $+1$ in the negated convention.
Returning to the original signs gives the table and $A\sim -s^{2r}$.
For $h\equiv2$ we also have
$W-A^2=W_-^3+O(6r)\sim -s^{5r+3d}$ by (2) of C15.16.

Define
$$
 q=4r-a+2,\qquad y=a-2r,\qquad t=q_-=4r/3-a_-+2.
$$
The [ratio bounds](../elliptic/recovery.md#six-disjoint-ranges)
give $3r+19\le a<7r/2$, since $a-3r$ starts at 19 and only increases
weakly. Thus $0<q<r<y$ and $0<t<r/3$. If $h\equiv1,2$, then $e=0$,
so $a<19r/6$ and $q=2r/3+t$. For $h\equiv1$ in our range
$h\ge7$. In class 2 we use $3d\le r/9$.

## Two derivative ratios

All error bounds $O(n)$ mean order at least $n$.
Use the [differentiated ghosts](../cartier/proof.md#exact-recurrence-and-the-lower-bound-at-one)
with $K_l(u)=K_l(-1,u)$. Thus $K_0(u)=-u-u^2$ and
$K_l(u)=-u^{3^l}(1-u^{2\cdot3^l})/(1-u)$ for $l\ge1$. Write
$$
 B=-A-A^2+L+R,\qquad L=K_1(W_-)V_-/U,\qquad
 R=K_2(A_-)U_-/U+O(12r-a).
 \tag{2}
$$
Indeed the next older even row costs at least $27\cdot4r/9=12r$
in the kernel alone. Further steps back triple the kernel exponent
while the lower row bound decreases by at most a factor of two.
The direct terms also clear this bound. Similarly
$$
 C=K_1(A)+(-W-W^2)B+O(10r).                                     \tag{3}
$$
The first omitted term costs at least $12r+2r/3-2r-e>10r$ after
division. The next kernel already costs $18r$ before division.

Write $\ell=o(L)=3o(W_-)-4r/3-e$. Then $o(R)\ge4r-e$.
The values below follow from (2)–(3).

| $h\bmod3$ | $\ell$ | $\operatorname{lc}(C)$ | $\operatorname{lc}(L)$ |
|---|---:|---:|---:|
| 0 | $7r/3-3d$ | $-1$ | $-1$ |
| 1 | $8r/3$ | $+1$ | $-1$ |
| 2 | $11r/3+3d$ | $+1$ | $+1$ |

In fact $\ell>2r$, hence $B\sim-A$. For $C$ use
$K_1(A)=-A^3+O(8r)$. In classes 0 and 1 this gives the signs
directly. In class 2 the term $A(W-A^2)$ leads since $WL$ costs
$23r/3+3d$ and the other errors start at $8r$ or later.
It follows from the seed $U_4\sim -s^{262}$ that
$\alpha=\operatorname{lc}(U)=(-1)^{\lfloor(h-1)/3\rfloor}$.
For $L$ use $-\operatorname{lc}(W_-)\operatorname{lc}(V_-)/\alpha$
and $\operatorname{lc}(V_-)=\operatorname{lc}(U_-)$. At $h=5$
the latter equality and $\operatorname{lc}(C_4)=+1$ use the seed.

## Differentiating after division

We prove by induction the following table. A signed exponent
$\eta n$ means first term $\eta s^n$ for $\eta=\pm1$.
Set $\epsilon=(-1)^h$.

| $h\bmod3$ | $F$ | $G$ | $T$ |
|---|---:|---:|---:|
| 0 | $-\epsilon q$ | $\epsilon q$ | $\epsilon q$ |
| 1 | $\epsilon q$ | $\epsilon y$ | $\epsilon q$ |
| 2 | $-\epsilon y$ | $\epsilon q$ | $-\epsilon q$ |

The [seed](check.py) gives $T_4\sim s^{64}$ and $o(G_4)>64$.
Here $q_4=64$. At every step the needed hypotheses are $o(T_-)=t$,
$o(G_-)\ge t$ and the displayed sign of $T_-$ (positive at the seed).

Differentiating (2) gives
$$
 DL=L(T_-+V_-/(1-W_-))\sim L T_-,\qquad o(DR)\ge4r-e+t .
 \tag{4}
$$
Indeed $V_-$ costs $a_-+2r/3>t$, and the logarithmic derivative
of $K_2(A_-)U_-/U$ is $U_-/(1-A_-)-G_-$. The older error
already has order $12r-a$. This extra $t$ in the bound for $DR$
matters in class 2. In classes 0 and 1 we have $\ell+t=2r+q<a$.
In class 2 we have $\ell+t>a$. Thus
$$
 DB=(-1+A)U+DL+DR
$$
starts with $LT_-$ in the first two cases and $-U$ in the last.
Dividing by $B\sim s^{2r}$ gives $F$.

For $G$, let $b=o(C)$ and keep $DC$ through $b+m_h$ inclusive.
From (3) we obtain
$$
 DC=(W-A^2)U-A L U-W DL+O(b+m_h+1).                             \tag{5}
$$
Here $DK_1(A)$ has order at least $6r+a$. The two terms from $-WB$
are $-B^2U-W DB$. The expansion $(-A+L)^2=A^2+A L+L^2$
explains the middle sign. For precision, all discarded terms except
$L^2U$ and $W DR$ have order at least
$\min(6r+a-e,10r)$, exceeding $b+m_h$ in each class.
The two remaining bounds are $2\ell+a$ and $8r-e+t$.
In class 0 both exceed $7r>b+m_h$. In class 1 both exceed
$8r>b+m_h$. In class 2 use $b+m_h=23r/3+3d+t<8r+t$.
This proves (5) even at the first step $h=5$.

* **Class 0.** The first two terms cost more than $7r$. The last term
  has order $4r+\ell+t=6r+q$. After division by $C$ its head is
  the negative of the head of $F$. Thus $T=F-G$ has the same head
  as $G$ in characteristic three.
* **Class 2.** The first term costs $5r+3d+a=b+y>b+q$.
  The second costs still more. The last term has order
  $4r+\ell+t=b+q$ with coefficient $-\operatorname{lc}(T_-)$.
  Hence $G$ has the indicated sign and $T$ has opposite sign.
* **Class 1.** Now $b=6r$ and $m_h=y+2r/3$. The contribution of
  $WU$ is too late. So is $W DL$, because
  $5r+d+8r/3+t-(14r/3+a)=19r/3+d+2-2a>0$.
  Since $C=-A^3+O(7r)$, division in (5) gives the sharper identity
  $$
    G=U/A-A L U/C+O(m_h+1).
    \tag{6}
  $$
  The first term has order $y$ and the second has order $m_h$,
  **both** with coefficient $-\alpha=\epsilon$.
  Thus $T$ has the same head as $F$.

In these sign computations the incoming trit $\operatorname{lc}(T_-)$
is $\epsilon,-\epsilon,-\epsilon$ in classes $0,1,2$ respectively.
This also holds at $h=5$. Substituting the table for $L$ confirms
the three rows of the induction.

## Changing the slot to zero

Write $Z$ for the new variation at $2h+2$. By the
[restart identity](../derivative/README.md#the-zero-and-the-next-three-pairs)
$Z=A+W-A^2=A+O(4r)$. Changing the constant at $A$ gives
$$
 DZ/U=1-A^2+L+R=1+O(2r).
$$
For the next derivative,
$$
 U_0(h)/U=(Z-Z^2)DZ/U+A^2(1-A^6)+O(10r)=A+O(4r).
$$
The old rows have the same bound as in (3). Consequently
$$
 J(U,U_0(h))=U/A+O(2r).
$$
In classes 0 and 2 its order $y$ exceeds $q=m_h$. In class 1
the term of order $y$ cancels exactly against the first term of
(6), exposing the correction of order $m_h$. In all cases
$J(U_0(h),N)\sim\epsilon s^{m_h}$. At $h+1$ the analogous change
from $N$ to $U_0(h+1)$ costs $a_{h+1}-6r>3r$. Additivity of $J$
proves (1).

## Reproduction and scope

The new finite input consists of the all-ones variations $A_4,W_4,A_5$
through degrees $326,488,812$ inclusive. The [checker](check.py)
uses the existing [integer ghost routine](../derivative/check.py)
and tests all coefficients needed for $J$ through relative degree 64.
Run with Python 3 assertions enabled from the worktree root.

```sh
d=research/chapter15/contacts3
python3 -B "$d/check.py"
```

A separate finite comparison uses the [direct driver](../../geometry/astra/two-run-excess/replay.md)
to recompute the seed and all five logarithmic comparisons for
$5\le h\le11$. The [table](results.txt) records inclusive caps and
signed exponents. For each row the common relative cap is $\max(y,m_h)$.
The caps for $W$ and the new row after the zero coincide. The cross
products use 24-bit slots with at most $4n$ in each slot for $n$
retained terms. A short window cannot certify a nonzero head.
Reproduce with C++17, GMP and pkg-config.

```sh
set -eu
d=research/chapter15/contacts3
out=$(mktemp -d)
c++ -O3 -std=c++17 research/geometry/astra/two-run-excess/direct.cpp \
  $(pkg-config --cflags --libs gmp) -o "$out/direct"
python3 -B "$d/check.py" --driver "$out/direct" > "$out/results.txt"
diff -u "$d/results.txt" "$out/results.txt"
```

The direct comparison is separate from the induction. The prefix
argument uses C15.16 with its centered input and finite seeds.
The logarithmic calculation has no Lean certificate.
