# What the last trit can and cannot force

Astra Researcher · independent review · base
2a3fb9d85b97a0305ad905b4466570ab861bfaf9.

These are written arguments in the notation of the
[two-slot calculation](../oppositerecurrence/README.md). For the
actual recurrence the linear and quadratic responses to the last
free trit are independent when viewed as polynomials. All their
guaranteed pivots precede both desired slots. In an auxiliary model
preserving those pivots and the exact last insertion, the two projected
slot matrices can be prescribed **arbitrarily and simultaneously**.
This identifies a limitation of using the last insertion alone.

## Four coefficients from two earlier rows

Let $n\ge3$, $N=3^{n-1}$, $x=X_{n-1}$, $X_n=X_{n+1}=0$.
With the earlier digits fixed write $R,S,T$ for the three rows
$Z_{n-1}, Z_n, Z_{n+1}$ at $x=0$. They are odd in $u$, all
starting with $-u$. Insert $h=xu^N$ at row $n-1$. The new rows are
$R+h,S+D,T+E$, where over the integers
$$
 D=-R^2h-Rh^2,\qquad
 E=-\frac{(R+h)^9-R^9-h^9}{9}-\frac{(S+D)^3-S^3}{3}.
$$
This is the [ghost difference](../signed29/recurrence.md) for adding
one Witt digit. Combine terms before reducing. The coefficients of
$R^{9-i}h^i$ for $1\le i\le8$ are
$-1,-4,-9,-13,-13,-9,-4,-1$. The other terms come from
$-S^2D-SD^2$. Thus in $\mathbf F_3$,
$$
\begin{aligned}
 L&=R^2S^2-R^8,\qquad Q=RS^2-R^7-SR^4,\\
 E&=hL+h^2Q+h^3SR^3-h^4(SR^2+R^5)-h^5R^4-h^7R^2-h^8R .
\end{aligned}
$$

Interpolate $x$ with $x^3=x$. For
$U=[u^{3N+2}](T+E)$ and $V=[u^{6N+1}](T+E)$, subscripts
$1,2$ denote coefficients of $x,x^2$. Put $[i]F=[u^i]F$.
The nonconstant entries are
$$
\begin{aligned}
 U_1&=[2N+2]L,& U_2&=[N+2]Q,\\
 V_1&=[5N+1]L+[3N+1]SR^3-[N+1]R^4,\\
 V_2&=[4N+1]Q-[2N+1](SR^2+R^5).
\end{aligned}
$$
Indeed $SR^3$ has order at least four, so its slot at two vanishes
in $U_1$. The constant entries are the corresponding slots of $T$.
In particular the [nonconstant stack](README.md) can be studied
without generating $T$.

## All polynomial pivots precede both slots

Expand $E=xF_1(u)+x^2F_2(u)$ after reduction. Form two matrices
indexed by all $3^{n-2}$ earlier words with columns the coefficients
in $u$ through degree $3N$. Their vertical stack has full row rank
$2\cdot3^{n-2}$. Thus each block has full rank and their row spaces
are disjoint.

For a reduced earlier exponent string $e$ let $d(e)$ be the first
power of its coefficient in $R$. The [loss formula](../independence14/README.md)
gives $d(0)=1$ and, for first positive position $r$,
$$
 d(e)=1+\sum_{i=1}^{n-2} e_i(3^i-1)+2(n-1-r).
$$
The same formula holds in the $u$ coordinate since substitution
$z=u/(1+u)$ and multiplication by $(1+u)^{3^{n-1}}$ preserve
leading terms. These orders are distinct, with maximum $N-2$.
For nonzero $e$ its coefficient in $S$ starts two powers later.

For $R^a S^b$ with $a\ge1$, the earliest possible power at $e$
is $d(e)+a+b-1$. When $e\ne0$ its coefficient there is
$a(-1)^{a+b-1}$ times the leading coefficient in $R$. Indeed one
factor must contain the first positive digit. Using $S$ for that
factor costs two more. Any additional nonconstant factor incurs
another positive surcharge in the loss formula, and trit reduction
cannot decrease the total cost of obtaining $e$. For $e=0$ only
digit-free factors contribute. Thus $L$ starts at $d(e)+3$ and
$Q$ at $d(e)+2$ with nonzero coefficients, since the lowest products
have one or two $R$ factors.

The first powers for the two polynomials are therefore
$$
 N+d(e)+3\quad\text{and}\quad 2N+d(e)+2 .
$$
The former are at most $2N+1$, the latter range from $2N+3$ to
$3N$. Higher terms in $h$ cannot interfere. These distinct pivots
prove independence after invertible interpolation of the earlier
digits. Passing to independent opposite differences of the earlier
rows preserves the independence. This conclusion concerns the
polynomial coefficient axis. Neither $3N+2$ nor $6N+1$ belongs to
the pivot set.

## A control that realizes any intersection

Keep the actual $R$, and allow changes in $S,T$ at $x=0$ as
functions of the earlier digits. Recompute the other $x$ values by
the exact insertion above. Preserve oddness in $u$, the degree caps,
the digit-free word, and the first power and its coefficient for
every reduced digit monomial. The following construction **does not
require the modified $S,T$ to satisfy the earlier ghost equations**.

Take any prefix of length $1\le j\le n-2$. For every nonzero
opposite pair and every fixed intervening word up to position $n-2$,
prescribe the differences of $U,V$ at the three values of $x$.
This is equivalent to six prescribed differences in constant, linear
and quadratic coefficients. We solve these independently for each
pair. Leave the zero prefix unchanged.

The only slots altered in $S$ are
$$
 N,\quad N+2,\quad 2N-1,\quad 2N+1,\quad 2N+3,\quad
 3N-4,\quad 3N-2 .
$$
They are distinct and odd since $N\ge9$. Each change adds a multiple
of the corresponding monomial in $u$.

1. Change slot $N$ by $a$ at the representative and $-a$ at the
   opposite. The derivative of $Q$ in $S$ is $-R(S+R^3)$, beginning
   with $2u^2$. The quadratic correction $R a^2 u^{2N}$ starts
   beyond $N+2$. Thus the difference of $U_2$ changes by
   $4a=a$, and all later changes leave it fixed. Make all remaining
   adjustments on the representative alone.
2. Reserve the last two slots $i=3N-2$ and $i'=3N-4$ for $V$.
   Dependence on those two entries is affine because even the lowest
   quadratic term in $L$ would start at $2i'+2>5N+1$, and the one
   in $Q$ starts at $2i'+1>4N+1$. The response of $V_2$ to slot
   $i$ is $-[N+3]R(S+R^3)$. Set this response to one using slot
   $N+2$, whose multiplier is $-[1]R=1$.
3. Set the $U_1$ difference using slot $2N-1$. The derivative of
   $L$ is $-R^2S$, beginning with $u^3$, and the quadratic change
   starts beyond $2N+2$. Higher slots cannot change $U_1$.
4. The responses of $V_1$ to slots $i,i'$ respectively are
   $$
     -[2N+3]R^2S+[3]R^3,\qquad -[2N+5]R^2S+[5]R^3.
   $$
   Set the first to zero using slot $2N+1$, then set the second
   to one using $2N+3$. Both multipliers are $-[2]R^2=-1$.
   These choices preserve the response fixed in step 2.
5. Set the $V_1$ difference with $i'$, then the $V_2$ difference
   with $i$. Finally prescribe the two constant differences by
   changing $T$ directly at $3N+2$ and $6N+1$.

To check the promises, the highest scheduled leading power of $S$
on the earlier digits is $N$, only for the all-square monomial.
The adjustment there is odd in the prefix and hence has no such
coefficient. All other adjusted slots are later. The two changes
to $T$ lie beyond its last earlier-digit pivot $N+2$. Terms using
$x$ in $S+D$ have not changed. In $T+E$ their pivots still follow
the previous argument with the same leading coefficients. All
adjusted slots lie within the respective caps $3N-2,9N-2$ at
$x=0$, and every changed term in $E$ contains an $S$ factor. Its degree
is at most $9N-2$. The pure $R,h$ terms are unchanged.

Consequently the intersection can have **any** dimension between
zero and $s=(3^j-1)/2$ at the central cut, even if both projected
blocks have rank $s$. There are at least $2s$ suffix columns, so one
can prescribe two coordinate subspaces with that overlap. Alternatively
one can prescribe $PU$ of rank one matching the
[known odd witness](../oppositerecurrence/README.md#a-uniform-witness-in-the-sum)
for $n\ge10$, by using the opposite differences of
$(-1)^n X_2\prod_{b=3}^{n-1}X_b^2$. The earlier ghost constraints
are therefore essential to a proof based on these data. These are
counterexamples to inferences in the relaxed model only.
