# Exchanging the two high branches at seven

Take a ternary unit-ending tie u of orders $(r,2r)$ with delayed sign
$\beta=[t^{2r}]B(u)$. Assume the exclusive [row windows](../transfer/README.md)
$W_0(u)>4r$ and $W_1(u)>6r$. In particular these hold before a
[first exceptional zero](../../../exploration/growth.md) on the
paper growth bounds. We work over $\mathbb F_3$ and write $O(>k)$
for order strictly above $kr$.

For either unit b the stem $s=u0b$ is a tie of depth $m=2r$ and
delayed sign b. Its [descent and companion](../origin/README.md)
are $F_s=A(s0(-b)(-b))$ and $G_s=A(s0bb0)$. **Their signed coefficients
are exchanged by changing only b.** More precisely,
$$
 F_s=(-\beta-b)t^{7m}+O(>14),\qquad
 G_s=(-\beta+b)t^{7m}+O(>14).
$$

Thus each u gives one high descent and one high companion, on
opposite stems. The exchange holds through degree $7m$ and need not
preserve the larger order. For example u = 101 gives companion order
61 at 10101 and descent order 60 at 10102.

## Why the sign is inherited

Write $a=A(u), f=B(u), X=A(u0), Y=B(u0)$.
The windows satisfy $W_{j+2}\ge3W_j$, so u meets the
[six bounds](../revisit/README.md). At $u0$ we have
$X=a+f$, $Y=a^3-afX+O(>4)$ and $C(u0)=f^3+O(>6)$.
Write $S=A(s)=Y-bX^2$ and $H=B(s)$. The unit identity gives leading
terms $-ba^2$ and $bX^4$ respectively. In particular $[t^m]S=-b$.
The [earlier sign calculation](../guard/descent.md) gives
$$
 E=H-bS^2=A(u0bb)=(-\beta-b)t^{6r}+O(>6).
$$

We check the correction at s independently of which sign is fast at u.
Two window shifts give
$$
 W_j(s)\ge\min(W_{j+2}(u),3^{j+2}r,T_j r)
$$
with unit costs $T_0=9,T_1=21$. Thus $W_0(s)\ge9r$,
$W_1(s)>18r$, sufficient for the six bounds at depth $2r$ by
the two-index inequality.

Put $R=C(s)-S^3$. The [scalar calculation](../transfer/README.md#second-step--preserving-the-precision)
uses $W_2(u)>12r$ and the ghost cutoff
$\min(9m,6m)=12r$ at s. It gives, through $10r$,
$$
 R\equiv-\Delta_1(0,a)-\Delta_0(b,X)
 \equiv -(a^9+520757X^9)/3+bX^{10}\equiv ba^{10}.
$$
Here congruences are modulo $3\mathbb Z_{(3)}$ on the specified
degrees. In the divided ninth power the common coefficient
$520758/3$ is divisible by three, and the only remaining term through
$10r$ has binomial coefficient $9$ before division.
Consequently $R+S^5=O(>10)$ for **both** b.

Use the [repeat expansion](../transfer/README.md#first-step--the-delayed-child)
at s with fast sign $-b$. It is valid through $14r$ because
$W_1(s)>18r$, $R$ has order $10r$ and omitted products involving R
begin at $3m+10r$. Thus
$$
 F_s=S^4 E+E^3+bS^5 E-S^2(R+S^5)+O(>14)
     = S^4 E+O(>14).
$$
This substitution does not require an upper bound on the order of E.
The coefficient of $S^4$ at $8r$ is one. Finally the
[companion identity](../origin/README.md) gives
$G_s-F_s=-bt^{14r}+O(>14)$, proving the two formulas.

## Direct test

Run `python3 research/chapter16/exchange7/check.py /tmp` with the
atlas tables through length twelve, Python 3, g++ and GMP.
The [replay](check.py) selects u by its two orders, checks the windows
and evaluates the two response polynomials using the
[integer ghost engine](../ancestry/scan.cpp). It checks every
coefficient through $7m$ on both branches. Separate atlas lookups
count failures of equality of the larger orders.

The [results](results.txt) give $2+2+10+18+86+194=312$ choices of u
through length six, yielding 312 stems in each high class. By the
[full counts](../origin/companion.txt) these exhaust both classes
through stem length eight. The larger orders differ in 64 pairs.
Exhaustion outside that census is a separate converse problem.

The [extended test](extended.txt), adding the argument `8` to the
command above, checks the signed coefficients for 2,856 choices of u
through length eight, hence 5,712 stems and 11,424 response polynomials.
It evaluates selected paths through length fourteen without requiring
a length-fourteen census. A dash omits the larger-order comparison.
