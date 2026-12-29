# C14.194 · Sharp moment bounds for even tail counts

Astra Researcher · cycle 30 task 1 · `codex/astra-14-moment30` · fetched base `02c0e2987b8cc39ab805d637f542d2e7919d08d1`

**For a four-prime witness it suffices that the quadratic score
$\sum (1+(-1)^r)(6-r)(10-r)B$ be positive.** This is sharp given the total and first two distinct-count moments on the even rows with a nonzero corrected edge. The test tolerates any mass at six and ten tail primes. At eight primes it charges one third of a four-prime success.

## Population and parity

Use the [capped family of C14.191](../comparison29/README.md#the-two-populations). Count each reduced fraction once. Write $r$ for the number of distinct tail primes, $2\le r\le11$, and $k=r-2$. Use $B=1$ when the corrected tail matrix has a nonzero edge before deleting one active section coordinate per side, zero otherwise. By the [local rank test](../comparison29/README.md#a-local-statistic), $B=0$ for $k=0,1$. At $r=2$ the certificate succeeds, and at $r=4$ it succeeds exactly for $B=1$. These statements include inactive coordinates and repeated factors. For $m$ factors with multiplicity, parity uses $(-1)^r=(-1)^m(-1)^{m-r}$. Losing the second sign can reverse a contribution.

Put $e=1+(-1)^k$. The cubic $e(4-k)(6-k)(8-k)B$ is $96[r=4]B$, and the quartic $e(2-k)(4-k)(6-k)(8-k)$ is $768[r=2]$. Odd orders vanish and each unwanted even order either gives a root or has $B=0$. The degree requirements three and four follow by counting those required distinct roots on the respective supports. The arguments use the cap. For example at $r=12$ both quadratic scores below would give positive weight to an unwanted row.

Let $n_{b,r}$ denote the mass of rows with edge indicator $b$ and distinct count $r$. Expanding on the same grid gives
$$
\begin{aligned}
\sum e(6-r)(10-r)B &=24 n_{1,4}-8 n_{1,8},\\
\sum e(4-r)(10-r)(1-B) &=32 n_{0,2}-16(n_{0,6}+n_{0,8}).
\end{aligned}
$$
Thus divide by 24 and 32 respectively, take the positive part **separately** and add for a lower bound on the total successes of the two specified routes. Other orders can have additional successes. The same four-prime calculation applies to edge weight $W$ or any nonnegative subcount of edges. A lower bound on successful $W$-mass divided by four gives a lower bound on successful fractions since $W=g_Ag_B\le4$ there. The moment classification for weighted histograms below imposes no additional restrictions on possible weights of individual edges.

## Exact interval for real masses

Discard odd rows. For $B=1$ take $x=(r-4)/2$, $M=3$. For $B=0$ take $x=(r-2)/2$, $M=4$. Each group has $x\in\{0,\ldots,M\}$, with target mass $h_0$ in a histogram $(h_0,\ldots,h_M)$. Write $N=\sum h_x$, $S=\sum xh_x$, $T=\sum x^2 h_x$. These require just the total and two ordinary moments of $r$ in each group. For any feasible triple,
$$
 L=\max\left(0,N-\frac{(M+1)S-T}{M}\right)
 \ \le h_0\le\
 H=\min_{1\le j<M}\left(N+\frac{T-(2j+1)S}{j(j+1)}\right).
$$
Every value in this interval occurs for nonnegative real masses. For $h_0<N$, normalize the rest by $N-h_0$. Its moment pair must lie in the convex hull of $(j,j^2)$ for $1\le j\le M$. The upper edge joins 1 to $M$ and the lower edges join consecutive integers, by strict convexity. The respective half-plane inequalities are precisely $h_0\ge L$ (including nonnegativity) and $h_0\le H$. Feasibility gives $0\le L\le H\le N$ since $T\le MS$ and $S\ge0$. If $H=N$, the last lower edge and $T\le MS$ imply $S=T=0$, so the whole mass is at zero. This includes the empty histogram.

The lower polynomial $(x-1)(x-M)/M$ has equality on $\{0,1,M\}$. For the upper bound using $j$, equality holds on $\{0,j,j+1\}$. A witness-free feasible law exists whenever $L=0$. These are statements about the available moments. Every allowed bin occurs abstractly under the two section relations. Use balanced fully active sides of size $r/2$, quotient by the two side sums and pull back the zero form for $B=0$ or a single nondegenerate plane with the other coordinates zero for $B=1$. This permits the extremizers in the abstract model. Arithmetic realization is open.

With only $N,S$ the sharp real lower bound is $\max(0,N-S)$ by mixing bins 0 and 1 when $S\le N$, or bins 1 and $M$ otherwise. The quadratic improves the untruncated expression by $(T-S)/M\ge0$. For instance one row each at $r=4,10$ with $B=1$ gives mean seven, missing the [first-moment test](../comparison29/README.md#a-sufficient-estimate-without-the-cap), while $L=H=1$.

## Sparse witnesses and integer fibers

A single positive score at arbitrarily large heights suffices for existence under the earlier transfer, with no uniform proportional gap required. For example $(1,n,0,0)$ in the $B=1$ group forces exactly one witness even as its normalized proportion tends to zero. Conversely $(1,0,3,0)$ and $(0,3,0,1)$ both have $(N,S,T)=(4,6,12)$. Adding the same mass at one to both gives arbitrary size. Even exact moments cannot always recover a sparse witness. An error bound that is only $o(N)$ cannot generally certify a bounded positive gap.

For unit counts there is a further distinction. Set
$$
 D=(T-S)/2,\quad A=N-S+D,\quad J=\lfloor D/3\rfloor .
$$
For feasible integer histograms every integer between the following endpoints occurs:
$$
 H_{\rm int}=\lfloor H\rfloor,\qquad
 L_{\rm int}=
 \begin{cases}
 \max(0,A-J)=\lceil L\rceil & (M=3),\\
 \max(0,A-\lfloor3J/2\rfloor)& (M=4).
 \end{cases}
$$
To see this, let $z=h_4$ (zero for $M=3$), $u=h_3+3z$. Solving the three equations gives
$$
 h_0=A-u,\quad h_1=S-2D+3u-z,\quad h_2=D-3u+3z,\quad h_3=u-3z.
$$
For $M=3$, $0\le u\le\min(A,J)$ and $3u\ge2D-S$. For $M=4$, $0\le u\le A$ and a choice of $z$ exists precisely when
$$
 \max(0,u-J)\le z\le\min(\lfloor u/3\rfloor,S-2D+3u)
$$
is a nonempty integer interval. This requires $2u\le3J$, $3u\ge2D-S$ and $6u\ge5D-3S$, and those conditions suffice. The lower constraints on $u$ give exactly $\lfloor H\rfloor$ for the largest $h_0$. All intermediate integers work.

For $B=0$ the histogram $(1,0,2,0,0)$ forces one integer witness, whereas $(0,8/3,0,0,1/3)$ has the same moments and none. This improvement is invisible after merely rounding $L$. It applies to actual counts with exact integer moments. It does not justify rounding estimated densities.

## Replay and limits

From the repository root run with Python 3.9+ and assertions enabled

~~~sh
python3 -B research/chapter14/rank30/check.py | diff -u research/chapter14/rank30/report.txt -
~~~

The [checker](check.py) audits the selectors and tests every histogram of total at most 16 for both grids (25,194 histograms). It also reads the [C14.188 fixed-window ledgers](../family28/README.md#population-and-replays) using positive tail rank to identify $B$. The [report](report.txt) gives exact two- and four-prime counts of 57 and 28 in the planned boxes, 28 and 10 in the replication. No even $r>6$ occurs there, so these samples do not test the loss at eight. No new sample was selected. The identities and extremizers are external to Lean. A positive-mass supply of edges before imposing the cap does not give these moments on the capped family or resolve C14.70.
