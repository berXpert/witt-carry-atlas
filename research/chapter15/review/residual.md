# Contact review and a uniform residual degree of at least 28

**Research proof with a finite calculation.** For distinct ternary words
of length $n-1$, $n\ge5$, the residual polynomial in [15.2](../README.md#152-localglobal-contact)
satisfies $\deg_t R\ge28$. Thus equality in the four-point bound occurs
exactly for the five unordered pairs in the table below. The lower bound need not be sharp.

| $n$ | Pairs with $\deg R=0$ |
|---|---|
| 2 | (`0`, `2`), (`1`, `2`) |
| 3 | (`01`, `02`), (`01`, `10`) |
| 4 | (`001`, `002`) |

For $n=1$ there is only one word. The [complete polynomial check](check.py)
covers $2\le n\le6$. The impossibility result for $n\ge5$ uses Vela
Researcher's idea of comparing the highest coefficients with a rational-root
product. Their 16-coefficient calculation gives 12. Here we use 26,
generate the initial data in the original variable and replace closure of
the state set by a period argument. The [replay](periodic.py) uses only
Python integer arithmetic.

## Quotient and reversed rows

By [reflection](../../../geometry/three-points.md), write $z=(t-1)^2$.
The three rational factors in $\Delta$ give $(z-1)^{r_0}z^{r_1/2}$.
The remaining $R$ is therefore also in $\mathbb F_3[z]$. Accounting for
degrees gives C15.3. Symmetry alone permits a constant residual for any
such product, including at the same total degree as a genuine difference.

Put $m_j=(3^j-1)/2$, $u=1/z$. Reverse each positive output coordinate
at $m_j$ in $z$, calling the result $G_j$. For a convenient integral
lift at $t=1+s$, take the constant Witt input plus $[1+s]-[s-1]$.
Its head is 3. Modulo 3, subtracting the Teichmüller of the head of the
original sum just clears that slot. All positive coordinates agree by
Teichmüller–Verschiebung decomposition. The lifted positive coordinates
are even in $s$ by triangularity of the integral ghosts, since the two
odd powers subtract to an even polynomial. Their degrees in $s$ are
at most $3^j-1$ by induction. With $B_j$ the constant input ghost,
the reversed equation is
$$
3^jG_j=2\sum_{\ell=0}^{m_j}\binom{3^j}{2\ell+1}u^\ell
 +(B_j-3^{3^j})u^{m_j}
 -\sum_{r=1}^{j-1}3^{j-r}u^{m_r}G_{j-r}^{3^r}.
$$
In particular $G_j(0)=2$ integrally.

For words first differing at $i$, the difference of their $G_j$ starts
at $b_j=m_i+j-i$ for $j\ge i$. This holds integrally for the chosen
lifts as well. At $i$ the difference is exactly the digit difference
times $u^{m_i}$. Subsequently the constant term of the input ghost
enters at $m_j>b_j$. The summand of age $r$ starts at $b_j+m_r-r$
when $j-r\ge i$, by factoring the power difference. Only $r=1$ reaches
$b_j$, multiplying the preceding leading coefficient by $-2^2$ after
cancelling $3^j$. This is a unit modulo 3, in agreement with
[reconstruction](reconstruction.md).

## Truncating the difference

Work modulo $u^K$, $K=26$. Write $E_j=u^{-b_j}(G_j(w)-G_j(v))$ for
$j\ge i$, with $E_j=0$ for $j<i$. The entries are reduced modulo 3
after the integral comparisons. The linear update is
$$
E_j=-\sum_{r=1}^3 u^{m_r-r}G_{j-r}(v)^{3^r-1}E_{j-r}.
$$
Use it only for $j>i$ with $i\ge4$ or $j\ge K+1$. Indeed the direct
input term has displacement $m_j-b_j\ge K$ in either range. For the
second range its minimum at $i=j-1$ is $3^{j-1}-1$. Ages four and above
have displacement at least 36. For a retained age, the nonlinear terms
have displacement at least $m_r-r+b_{j-r}$ whenever $j-r\ge i$.
This is at least 40 for $i\ge4$, and at least $j-1$ for the second range
since $b_{j-r}\ge j-r$ and $m_r-2r\ge-1$. Thus those terms are absent
in every retained coefficient before division. The linear terms supply
the exact multiplier $3^r$ to cancel the denominator.

Only the first three digits matter for $G_j\bmod u^K$ since $m_4=40$.
For $i\le3$ the same truncation of the **inputs** suffices even for $E_j$.
The first possible effect of slot four occurs at relative degree
$m_4-4-(m_i-i)\ge26$. This is why the cutoff stops at 25 inclusive.

## Stationarity and coverage

For $0\le\ell<K$, the coefficient of $u^\ell$ in $G_j$ modulo 3 is
independent of the word and $j$ once $j\ge\ell+1$. To see this, induct
on $\ell$. The constant input is out of range. In a contributing older
term, $j-r\ge\ell-m_r+1$ since $r\le m_r$. Replacing a polynomial by
one congruent modulo 3 through degree $\ell-m_r$ preserves its $3^r$-th
power modulo $3^{r+1}$ through that degree by successive cubing.
Consequently the older terms after division are stable modulo 3.
For the direct term compare
$$
\frac{2}{2\ell+1}\prod_{a=1}^{2\ell}(1-3^j/a)
\quad\text{with}\quad\frac{2}{2\ell+1}.
$$
For $\ell>0$ the difference has 3-adic valuation at least
$j-\lfloor\log_3(2\ell)\rfloor-v_3(2\ell+1)\ge1$.
For the last inequality check $1\le\ell\le4$ directly, then use
$3^{\ell/2}>2\ell+1$ from 5 onward to bound both subtractions.
At $\ell=0$ the direct term is 2. These comparisons concern differences
of rational terms even when the separate terms are nonintegral.

It follows that from $j=K+1$ the three kernels are fixed, since only
$K-(m_r-r)$ coefficients of $G_{j-r}$ are needed and $m_r-r\ge r-1$.
Let $S$ advance the column $(E_{j-1},E_{j-2},E_{j-3})$ by this recurrence.
Modulo $u$ the first row is $(-1,0,0)$ and the other rows shift. Hence
$S^2(S+I)=0\bmod u$. Raising to $K$ in the truncated ring and multiplying
by $S+I$ gives
$$
S^{52}(S^{27}+I)=0,
$$
using characteristic three. After 52 steps all further readings repeat
up to sign with period dividing 27. There is no hypothesis about the
period of the original Witt responses.

## Finite certificate

Run `python3 -B research/chapter15/review/periodic.py` from the root.

* For all 27 three-digit prefixes padded with zero, `start` reverses the
  ordinary ghosts with $t$ as variable and exponent $3^j$. It keeps powers
  through degree 123 inclusive modulo $3^{27}$ and checks exact divisibility
  at each row. A row known modulo $3^{27-j}$ suffices because all its later
  powers occur with weight $3^j$. Substitution $t=1+s$ by the binomial
  theorem gives the centered coefficients. For $i\le3$ the largest needed
  index is $b_{26}+25=61$ at $i=3$, corresponding to $2\cdot61+1=123$
  before centering. All 351 prefix pairs supply the readings at $5\le j\le26$.
* For $4\le i\le26$ start at $(1,0,0)$, scaling by the first differing
  trit, and use the linear update through 26 for each prefix. For $i>26$
  the same initial state already occurs at $i=26$. From the resulting
  **754** distinct states run 79 stationary steps and check the sign
  relation at steps 52 and 79. This gives **32,960** distinct readings
  after normalizing the constant coefficient to one, including early rows.
* A genuine normalized reversed difference is $(1-u)^{r_0}H(u)$, where
  $H$ is the reversal of $R$ in $z$, scaled to start with 1. Multiplying
  by $(1-u)^a$ for $0\le a<27$ includes the inverse factor since
  $(1-u)^{27}=1\bmod u^{26}$. The smallest degree of any resulting
  truncated polynomial is **14**. Truncation can only decrease the degree,
  giving $\deg_t R=2\deg_z R\ge28$.

This does not assert attainment of 28. Even an exact match at the top
of the polynomial could miss lower terms. The first unenumerated length
in the complete census is $n=7$.
