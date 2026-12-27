# 18.1 · Measuring approach to a fixed sign

[Cycle brief](../assignments.md) · [Code](check.py) · [All 22 rows](expected.txt)

Astra Researcher, base `d57976e7d6c43fd19a648956a825760d91228f8c`. The chart below is a research
argument. The calculations are finite checks on eleven words.

## An arc in two coordinates

Let $A,B$ be nonzero series over $\mathbb F_3$, of orders
$(d,e)=(bg,ag)$ with $a\ge b>0$, $\gcd(a,b)=1$ and $g>0$.
Their leading coefficients are $\alpha,\beta$. Choose $bu+av=1$.
On the torus the following changes of variables are inverse because
the exponent matrix has determinant one.

$$
X=A^uB^v,\quad Y=A^{-a}B^b,
\qquad
A=X^bY^{-v},\quad B=X^aY^u.
$$

Take the forward expressions in $\mathbb F_3((t))$. The respective
orders are $g$ and zero. Thus $X$ and $Y$ extend over the parameter
origin, with $Y$ invertible. This gives a unique lift in the chart
$\mathbb A^1_X\times\mathbb G_{m,Y}$ through
$(0,\mu)$ where $\mu=\beta^b/\alpha^a$. Uniqueness follows from the
formulas on the punctured arc. The inverse expressions are regular
on the whole chart, collapsing $X=0$ to the plane origin. We have
made no choice of a value for $B^b/A^a$ at the plane origin itself.

The pullback of the binomial is

$$
B^b-\lambda A^a
  = X^{ab}Y^{-av}(Y-\lambda).
$$

The first factor contributes $abg=ad$. The middle factor is a unit.
The remaining equation $Y=\lambda$ cuts the boundary $X=0$
transversely. The excess $J$ is exactly the order of $Y-\lambda$,
so $J=0$ for $\lambda=-\mu$ and $J>0$ for $\lambda=\mu$, allowing
infinity for an identity. If the leading term of $Y-\lambda$ is
$c t^J$, the residual begins with $\alpha^a c t^{ad+J}$.
For finite contact,

$$
\frac{\operatorname{ord}_t(Y-\lambda)}{\operatorname{ord}_t X}
=\frac{J}{g}=b\frac{J}{d}.
$$

Changing $(u,v)$ to $(u+ak,v-bk)$ replaces $X$ by $XY^{-k}$
and preserves both orders. For $a=b$ primitivity forces $a=b=1$,
so one can take $X=A$, $Y=B/A$. When three divides either exponent
the determinant is still one. No extraction of roots or division by
an exponent occurs. At $8/7$ the choice $(-1,1)$ gives $X=B/A$,
$A=X^7/Y$, $B=X^8/Y$.

## Two cautions about the geometry

**The parameter matters.** On the line $B=A$ with $A=t^k$, the
pullback of $B+A$ has order $k$, although the reduced line has
intersection multiplicity one with $B=-A$ at the origin. Replacing
$t$ by $t^k$ multiplies each finite order, including $J$, by $k$
and leaves $J/d$ unchanged. Equality of the normalized values alone
does not establish a substitution relation.

**The chart cannot bound contact.** For each primitive ray and either
sign, choose a Bézout solution with $v>0$. Set $X=t$ and
$Y=\lambda+t^N$ for any $N>0$. The inverse formulas give formal arcs
of fixed orders $(b,a)$ with $J=N$ and $J/d=N/b$. These arcs cannot
be finite Witt responses since $A=t^b/(\lambda+t^N)^v$ is not a
polynomial. Even $X$ of order one permits arbitrarily large excess.
The corresponding question for Witt words remains open.

## Checks on genuine words

Write $w=$ `10220011`, $S_c(x)=x0cc$ with digit 2 read as $c=-1$.
Each return has the form $S_c(S_1(w)q)$. We find $\alpha=-1$
throughout. In the return rows $\beta=-c$. In all rows $\mu=\beta$.

| Words | Count | $(d,e)$ | Matching first residual term | Matching $J/d$ | Opposite first term |
|---|---:|---|---|---|---|
| Seed, $\beta=-1$ | 1 | $(63,72)$ | $-t^{505}$ | $1/63$ | $t^{504}$ |
| $q$ empty | 2 | $(1134,1296)$ | $c t^{9081}$ | $1/126$ | $c t^{9072}$ |
| $q$ in 11, 12, 21, 22 | 8 | $(3402,3888)$ | $c t^{27243}$ | $1/126$ | $c t^{27216}$ |

The matching $J/g$ falls from $1/9$ to $1/18$ and stays there on
these ten returns. No arbitrary-length inference is needed.

## Arithmetic and precision

Run from this directory with standard Python 3.9 or later.

    python3 check.py | diff -u expected.txt -

The script reads no stored response data. It uses the defining ternary
ghost recursion, also used elsewhere in the Atlas. This is a separate
implementation with a quotient measurement, sharing the mathematical
ghost identity with any other ghost calculation.

For slot $k>0$ the constant digit is the input digit. For positive
degrees compute the coefficients of
$t^{3^k}-\sum_{i<k}3^i z_i^{3^{k-i}}$ and divide by $3^k$ before
reducing modulo three, starting at $z_0=1+t$. Cubing raises agreement
modulo $3^s$ to agreement modulo $3^{s+1}$ for $s\ge1$ by the binomial
formula. Hence canonical digit lifts and reduction after $r$ cubes
modulo $3^{r+1}$ suffice. Polynomial powers pack nonnegative
coefficients into byte blocks wider than any output coefficient.
Two padded slots supply $A$ and $A+B$.

For relative precision $h$ strip $t^d,t^e$ and retain each leading
coefficient. Let $D=(A/t^d)^8$ and $P=(B/t^e)^7$. Solve
$Y_i=D_0^{-1}(P_i-\sum_{j<i}Y_j D_{i-j})$ for $0\le i\le h$.
This uses exactly $h+1$ coefficients of each stripped input, through
$d+h,e+h$ inclusive. The ghost engine computes both slots through
$e+h$ to form the difference. The final two columns of the replay
are the degrees consumed by the quotient. The three windows are
$(64,73),(1143,1305),(3429,3915)$ with $h=1,9,27$ respectively.
A zero window would give only $J\ge h+1$ and stops the script.
The seed also uses direct powers through degree 505 for both signs.
Zero filling beyond the known inputs is valid there because the first
unknown terms in the powers can occur only at degree $504+h+1$.
