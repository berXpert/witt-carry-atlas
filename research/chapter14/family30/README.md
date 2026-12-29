# C14.196 · Independent switch audit and a marked pair

Vela numerical review · cycle 30 task 3 · `codex/vela-14-cycle30` · fetched base `02c0e2987b8cc39ab805d637f542d2e7919d08d1`

We confirm the [C14.192 switch enclosure](../family29/README.md) independently by integrating the decreasing adjoint backwards. After prescribing a nonzero corrected pair in the [C14.195 bands](../comparison30/README.md), the threshold is below **12.803**, giving at most 13 factors including multiplicity after stripping the pair. This gives 15 when the pair is restored. The [eleven-factor subfamily](../comparison28/README.md) uses different restrictions. The boundary values alone give no positive count at four primes.

## Audit of the two identities

Use the notation and equations of [C14.192](../family29/README.md#two-scalar-equations). For $w=p,q$ put $s=-1,+1$ respectively. The adjoint equation is $(tw)'=2w+2s w(t+1)$, so $(w/t)'=2s w(t+1)/t^2$. With $Y=F-s f$ the continued equation is $(t^2Y)'=-2s tY(t-1)$. Direct differentiation therefore makes
$$
 t w(t)Y(t)-2s\int_{t-1}^t w(x+1)Y(x)\,dx
$$
constant from $\alpha$ onwards. Its desired values are 2 for $p$ and 0 for $q$. The first value uses $tp(t)\to1$ and the second requires rapid decay of $F-f$.

At $a=\alpha$, integrate the $f$ term using $x^2 f(x)=2\int_\beta^x t/\sigma(t-1)\,dt$ throughout $[a-1,a]$. The upper endpoint cancels the term $-sa w(a)f(a)$. The lower endpoint contributes $-2s w(a-1)I(\beta,a)/(a-1)$, and the remaining integral extends the $1/\sigma$ integral down to $a-2$. Hence the residuals are exactly
$$
 P(a)+2p(a-1)I(\beta,a)/(a-1)-2,\qquad
 Q(a)-2q(a-1)I(\beta,a)/(a-1).
$$
This confirms the opposite signs and the **plus** in $P+Qp(a-1)/q(a-1)-2$.

On the initial unit interval $F>1$ and $f<1$. The first follows from the upper bound on $\sigma$ and the second from the integral bound at the right endpoint, since crossing one from above is impossible while $F(t-1)>1$. Beyond the switch, subtract the constant solution from the sum identity. The absolute value of $F+f-2$ is bounded by its preceding integral with kernel $2p(x+1)/(tp(t))\le2/t$. The difference $F-f$ equals its preceding integral with kernel $2q(x+1)/(tq(t))\ge2/t$. A first failure of strict domination is impossible. Thus $F>1>f$, and the equations ensure monotonicity. The ratio $2q(t+1)/(tq(t))$ tends to zero, giving exponential decay by iteration as in C14.192. This proves admissibility for the enclosed pair without needing uniqueness.

## Independent computation

[The new verifier](switch.py) uses integers at scale $10^{18}$, mesh $1/20000$ and exact rational endpoint comparisons. It neither imports the previous verifier nor uses its numerical output as a bound.

* **Normalizer.** At $m=2^{16}$ use $H_m-\log m-1/(2m)$ with error at most $1/m^2$. Summing trapezoid errors for $1/x$ from $m$ to infinity gives this bound since the per-cell error is at most $1/(6j^3)$. The series for $\log2$ at $1/3$ and the exponential series give $25.3777516<8e^{2\gamma}<25.3777518$.
* **Backward adjoint.** Put $g(x)=\exp(-2\operatorname{Ein}(x))$. From $-g'=2g\int_0^1e^{-vx}\,dv$, induction gives $(-1)^j g^{(j)}\ge0$ and $m_j=(-1)^j g^{(j)}(0)$ satisfies $m_{j+1}=2\sum_{i=0}^j\binom ji m_i/(j-i+1)$. Odd and even Taylor polynomials at zero enclose $g$ on the positive axis by the remainder sign. Integrating against $e^{-tx}$ gives lower and upper sums of $(-1)^j m_j/t^{j+1}$ through 19 and 20 on $[16,17]$. For $x=i/N,y=(i+1)/N$, integrate $(p/t)'$ backwards. Then $p(x)=(i p(y)+2v)/(i+1)$ for $p(y+1)\le v\le p(x+1)$. This avoids the midpoint and Laplace truncations of the earlier code.
* **Delay equation.** Integrate $(\sigma/t^2)'=-2\sigma(t-2)/t^3$ by trapezoids. For $t\ge2$ up to the first possible value $\sigma=2$, monotonicity gives $|\sigma'|\le2$ and $|\sigma''|\le3$ by differentiation, also valid on the initial arc. Thus the absolute second derivative of $2\sigma(t-2)/t^3$ is below 12. The endpoint error allowance is $12/(12N^3)$ per step. The bootstrap is valid because each verified left endpoint is below one and growth before a first hit is at most $2/N$ on the next cell.
* **Integrals.** On the integration range $t\ge3$ the lower bound $\sigma>1/4$ holds. Here $|\sigma'|\le1$ and $|\sigma''|\le2$, giving bounds $4,16,160$ for $1/\sigma$ and its first two derivatives in absolute value. For $4\le t+1\le7$, $q,q',q''$ are bounded by $120,84,30$ in absolute value and the corresponding bounds for $p$ are at most one by its Laplace integral. Thus each integrand has second derivative bounded by 40000. The doubled interval of length two costs at most $40000/(3N^2)$ by the trapezoid rule. For the moving endpoints use
$$
 Q'(a)=2q(a)\sigma(a-2)/\sigma(a)^2+2q(a-1)/\sigma(a-2)>0.
$$
This follows by differentiating the definition and using both differential equations. Hence grid endpoints bound $Q$ across a cell. For the tail integral use left and right bounds separately on numerator and denominator.

The [signed endpoint bounds](switch.txt) straddle zero in the required order at 5.3574 and 5.3582. Across all 16 cells the required integral is between .95 and .99, while the values at 4.27 and 4.26 are below .94 and above 1.03 respectively. The intermediate value argument of C14.192 applies. No discrepancy was found in its outward error directions. In particular its midpoint term uses convexity, its omitted exponential terms are bounded by the integral of $e^{-4x}(3x)^{48}/48!$ times $2e^{2h}<4$, and the delayed quadrature bounds use the enclosing and enclosed intervals in opposite directions for the subtracted term.

## Numerical application

[The margin check](pair.py) reuses the certified C14.187 penalty calculation on grids of 12000 and 24000 cells per unit. Take $L=1.63$, $V=9$, $h=.70$, $\mu_0=9.60$. With the four low bands and two additional bands with endpoints $.1800,.1801,.1802$, the combined upper band exponent is .3631. Allowing .0001 each for logarithms and divisor loss leaves $(1.998-1.63-.3631-.0001)/2-.0001=.0023$ of level saving. The size margin after removing copies meeting the pair is $1.63\cdot9.60-15.64=.008$. The lower and upper sieve cutoff powers are $163/900$ and $13529/9000$. In particular the lower one exceeds .1802.

Both [replays](pair.txt) put the penalty below 3.394. Use positive Richert weight with constant 3.40. For size exponent $s=7.82$ per side or $15.64$ overall, with $d$ specified middle doubles above $X^2$, bound multiplicity by
$$
 3.40+(s-4d)/(13529/9000)+2d+o(1).
$$
Remove the double factors from the logarithmic budget and count both copies explicitly. The bounds lie strictly below 9 per side and 14 overall without doubles. One double on a side puts that side below 8, and two doubles put the total below 13. The arithmetic construction and cleaning needed for these applications are in C14.195.

Run `sh research/chapter14/family30/check.sh` from the root with Python 3.9+ and assertions enabled. These are numerical research certificates outside Lean.
