# C14.192 · Certifying the dimension-two switches

Vela numerical review · cycle 29 task 3 · `codex/vela-14-cycle29` · fetched base `f8682965edac8ab642cac62745936e7a855e812f`

**The [C14.187 enclosure](../comparison28/README.md#independent-numerical-certificate) can be used without an input from a rounded table.** We construct an admissible DHR solution with
$$
5.3574<\alpha<5.3582,\qquad 4.26<\beta<4.27.
$$
These are existence bounds. We do not need uniqueness of the switches. The earlier arithmetic, distribution and sieve theorems remain inputs. The eleven-factor conclusion applies to low or absent bands.

## Two scalar equations

We use [Booker and Browning, Theorem 3.1 and §5.2, equations (11)–(15)](https://arxiv.org/pdf/1511.00601#page=11). For clarity we verify sufficiency below. Write $\sigma$ for the dimension-two function of C14.187. Put
$$
 p(t)=\int_0^\infty e^{-tx-2\operatorname{Ein}(x)}\,dx,\quad
 \operatorname{Ein}(x)=\int_0^x(1-e^{-v})\,dv/v,\quad
 q(t)=t(t-3)^2-8/3.
$$
The functions satisfy $(tp)'=2(p(t)-p(t+1))$ and $(tq)'=2(q(t)+q(t+1))$ by integrating the derivative in $x$ of $x e^{-tx-2\operatorname{Ein}(x)}$ and by expansion. On the needed range $t\ge4.35$, $p$ is positive decreasing and $q$ positive increasing.

For $a$ in the closed upper bracket define
$$
 P(a)=\frac{ap(a)}{\sigma(a)}+2\int_{a-2}^a\frac{p(t+1)}{\sigma(t)}dt,\qquad
 Q(a)=\frac{aq(a)}{\sigma(a)}-2\int_{a-2}^a\frac{q(t+1)}{\sigma(t)}dt.
$$
The [integer verifier](switch.py) encloses
$$
 H(a)=P(a)+Q(a)p(a-1)/q(a-1)-2
$$
in $[-609,-127]$ millionths at the left endpoint and $[309,790]$ millionths at the right. By continuity take a zero $\alpha$. To solve the other equation set
$$
 I(b,a)=\int_b^{a-1} t/\sigma(t-1)\,dt,\qquad
 J(a)=Q(a)(a-1)/(2q(a-1)).
$$
Across all 80 cells, $0.95<J(a)<0.99$. Uniformly $I(4.26,a)>1.03$ and $I(4.27,a)<0.94$. The strictly decreasing dependence on $b$ gives $\beta$ in the stated bracket with $I(\beta,\alpha)=J(\alpha)$. This solves both equations without assuming a numerical approximation to either switch.

## Why this solution works

Start $F=1/\sigma$ through $\alpha$ and $f=0$ through $\beta$. Continue by $(t^2 F)'=2t f(t-1)$ and $(t^2 f)'=2t F(t-1)$ after the respective switches. The method of steps gives continuous functions. Up to $\alpha$ we have $\sigma<1$ by monotonicity and the endpoint enclosure. Also $f(\alpha)<1$ by the checked bound $2I(4.26,5.3582+1)<5.3574^2$. On $(\beta,\alpha]$ the derivative at any crossing of $f=1$ is positive, so $f<1$ throughout. Thus $F$ decreases and $f$ is nondecreasing there.

Put $z=F-f$ and $y=F+f-2$. For $t\ge\alpha$,
$$
 tq(t)z(t)=2\int_{t-1}^t q(s+1)z(s)\,ds,\qquad
 tp(t)y(t)=-2\int_{t-1}^t p(s+1)y(s)\,ds.
$$
Indeed differentiating the two differences gives zero after the switch. At $\alpha$ insert $t^2 f(t)=2\int_\beta^t s/\sigma(s-1)\,ds$ on $[\alpha-1,\alpha]$. Integration by parts using $(p/t)'=-2p(t+1)/t^2$ and $(q/t)'=2q(t+1)/t^2$ gives initial differences
$$
 Q(\alpha)-2q(\alpha-1)I(\beta,\alpha)/(\alpha-1),\qquad
 P(\alpha)+2p(\alpha-1)I(\beta,\alpha)/(\alpha-1)-2.
$$
Both vanish. The constant in the second identity uses $tp(t)+2\int_{t-1}^t p(s+1)ds=1$ by differentiation and $tp(t)\to1$.

Initially $z>|y|$ on $[\alpha-1,\alpha]$. A first loss of this strict inequality contradicts the integral identities, since $p(s+1)/p(t)\le1\le q(s+1)/q(t)$ over the integration interval. Thus $F>1>f$ persists and the differential equations give the required monotonicities. Finally $z(t)\le 2q(t+1)z(t-1)/(tq(t))$ with coefficient eventually below $e^{-1}$. Iteration gives the required exponential convergence. This check avoids choosing a switch pair by rounded values or presuming all solutions coincide.

## Outward bounds

All decisions use integers and rational arithmetic. The grid for $\sigma$ has 100,000 cells per unit and scale $10^{32}$. The [C14.187 delay recurrence](../comparison28/README.md#independent-numerical-certificate) uses monotonicity, including beyond the proposed upper switch. The harmonic sum and Taylor bounds for $8e^{2\gamma}$ are repeated here.

For $p(u)$ on $4\le u\le7$ use 16,000 midpoints over $[0,8]$ with spacing $h=1/2000$. The omitted integral is at most $e^{-32}/4<2^{-32}$. The integrand is convex since $\operatorname{Ein}'$ decreases. On each cell the midpoint error lies between zero and $h^2/8$ times the integral of the second derivative there (integrate the tangent remainder). The total is at most $9h^2/8$ by the derivative at zero.

At each midpoint enclose $w=7x+2\operatorname{Ein}(x)$ with the alternating series through terms 56 and 57, whose subsequent terms decrease. For $L=2^{50}$ use
$$
 (1-w/L)^L\le e^{-w}\le(1+w/L)^{-L}.
$$
Repeated squaring rounds outwards. Accumulate 48 midpoint coefficients of $e^{-w}x^j/j!$ and evaluate at $7-u$ by Horner's rule. The discarded contribution is bounded by the midpoint sum of $e^{-4x}(3x)^{48}/48!$ with spacing included. On the right half of each cell the latter integrand is at least $e^{-2h}$ times its midpoint value. Thus this sum is bounded by $2e^{2h}$ times its integral on the positive axis, less than $(3/4)^{48}$.

For $P$ use decreasing integrands on cells of length $10^{-4}$. For $Q$ bound numerator and denominator separately on cells of length $10^{-5}$. For $a$ in $[x,y]$, the integration domain contains $[y-2,x]$ and lies inside $[x-2,y]$. Positive integrands permit lower and upper sums on these two domains. The same endpoint technique bounds $I$. The [report](report.txt) gives the signed endpoint enclosures and the uniform integral tests.

## Factor audit and replay

The new bracket permits the wider C14.187 propagation unchanged. Its two grids give thresholds below 10.988 and penalties below 3.49 in the low case. Independently, [audit.py](audit.py) checks the strict margins from rounded **upper** bounds on the two grid outputs. For level power $L$, band product power $b$ and $\eta=.0001$, the error relative to each small-class area saves at least
$$
 (1.998-L-b-\eta)/2-\eta\ \ge\ .0004.
$$
This uses $Qv'\le X^{L+b+\eta}$ in the [aggregate estimate](../comparison28/README.md#transfer-to-actual-fractions), with $Q$ here the band product. The sum of small-class areas is comparable to the aggregate parameter. Every size margin $L\mu_0-s$ is positive. In the narrow cases this uses the removal of copies meeting the band product. The upper cutoff exponent is below 1.89, so the square-removal estimate still saves a power even with the .02 gcd split.

For low bands $\log w/\log X\to 1.992\cdot10.4/11$. On the same positive-weight set the gaps below 8 per side and 12 total are respectively $84887/323700$ and $4687/323700$ before vanishing errors. See the [slack ledger](slack.txt). Hence the integer caps are seven and eleven, counting multiplicity. These arguments give no parity estimate or exact-rank witness.

Run `sh research/chapter14/family29/check.sh` from the root with Python 3.9+ and assertions enabled. This repeats the switch calculation, both prior grids and the independent margin audit. These are research proofs and finite computations outside Lean.
