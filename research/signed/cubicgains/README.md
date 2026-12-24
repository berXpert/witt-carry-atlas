# 14.7 · Cubic rank gains on 731, 1073 and 1178

Vela · `codex/vela-cubic-gains` · fetched base `4dd8e7948cc4b2ebd8283d3804acb285fdaf1ed7`

**Each of the three curves gains exactly two ranks over the real cubic field.** The [point certificates](replay.txt) prove the gain of at least two independently of signed interpolation. The matching upper bound uses the [signed argument](../cubic/README.md#from-points-to-signed-factors) and the earlier degree measurements. These are research arguments outside Lean.

## Rank certificates

Take $K=\mathbf Q(t)$ with $t^3-3t+1=0$ and $\sigma(t)=t^2-2$, so $K=\mathbf Q(\zeta_9)^+$. Interpret a triple as the coefficients of $1,t,t^2$. In each row put $x=dX/Y$. The [exact check](verify.gp) finds both roots of $z^2=x(x-d)(x+d)$ in $K$ and verifies one point $P=(x,z)$, its conjugate and their difference. In the GP output the variable `y` within each coordinate denotes $t$.

| $d$ | $X$ | $Y$ |
|---:|---|---|
| 731 | $(162220,-153852,-179744)$ | $(-34056,-166324,1304448)$ |
| 1073 | $(-604276528,1833507856,-269141776)$ | $(2453695568,-8691542672,4683055024)$ |
| 1178 | $(-62601500,841229312,-522404048)$ | $(425090972,-1255403280,638311328)$ |

Both 71 and 163 split completely in $K$, and both are good on each curve. The reduction orders are 72 and 164. Prime-to-residue-characteristic torsion injects at each prime, and neither residue characteristic divides the other group order. Thus torsion has order dividing four. The four rational points killed by two exhaust it. On that group the trace is multiplication by three, hence injective.

Since $x$ is nonrational, $H=\sigma P-P$ is nonzero. Its trace is zero, so it has infinite order. On the rational trace kernel $\sigma^2+\sigma+1=0$, irreducible over $\mathbf Q$, giving independence of $H,\sigma H$ modulo torsion. Together with the two rational ranks certified by PARI, this proves rank at least four.

For the reverse inequality write the gain as $2m$. By the [two signed divisibilities](../cubic/README.md#from-points-to-signed-factors) derived from the [Pollack–Rubin CM main theorem](https://arxiv.org/pdf/math/0509604#page=15), the two signed distinguished degrees must be at least $2+2m$ and $2+2(m-1)$ in some order. Here 3 is inert, good supersingular with trace zero, and the rational rank is two. Rational 3-torsion is already excluded by the reductions above. The [original](../atlas/atlas.csv) and [additional](../unit-tests/comparison.csv) samples give minus degree two on all three curves, so $m\le1$. The [primitive-layer tests](../delays/README.md#which-twists-can-gain-rank) exclude any further gain in the cyclotomic tower. In particular, one cubic orbit can give a rank gain even when there is no extra common signed zero.

## Discovery by a conic sieve

The previous short-vector trial with squared cutoff 3000 gave no witnesses. A larger trial on $X=A U^2,\ Y=B V^2$ with modular filters and absolute embedding cutoff 85000 for each of $X,Y$ also missed all three. The successful search imposed a third square condition before enumerating. No completeness assertion enters the proof.

Seek
$$
 X=A U^2,\quad Y=B V^2,\quad X-Y=C W^2,\quad X+Y=D Z^2 .
$$
The chosen $dABCD$ are squares. Indeed in the order 731, 1073, 1178 their roots can be taken as $731,2146t,1178(3-t^2)$. Thus $dXY(X-Y)(X+Y)$ is a square, as required for $x=dX/Y$. In choosing the square classes, assign the inert factor $43,29,31$ respectively to $B$, and allocate the three places above the split factor $17,37,19$ among the four forms. Include units and factors at two. We tried locally compatible patterns by testing the four square cosets modulo eight and the unit residues at the odd bad places. [search.cpp](search.cpp) retains just the three successful choices, with explicit small seeds $(u,w,z)$ on the conic
$$
 2A u^2-C w^2=D z^2.
$$
The seeds were obtained by matching $2Au^2-Cw^2$ against $Dz^2$ on coefficient boxes through six.

For $r,s\in\mathbf Z[t]$ put
$$
 L=2Ar^2-Cs^2,\quad M=4Aur-2Cws,\quad
 (U,W,Z)=(uL-rM,wL-sM,zL).
$$
Substitution gives the same conic. Take $Y=X-CW^2$. It remains to test $BY$ for squareness. For each split auxiliary prime in the code away from $d$ and each root of the cubic modulo that prime, precompute the admissible residues of $r$ at each $s$. A bit mask intersects these tests for all possible constant coefficients of $r$. Each survivor supplies only a candidate. The independent exact point check is decisive.

The initial runs used coefficient bounds 12 then 23. For 1073 the next trial took $-31$ through 32 on the constant coefficient of $r$ and absolute bound 36 on the other five coefficients. The trimmed replay uses symmetric absolute bounds **8, 27, 17** on 731, 1073, 1178 respectively, keeping $s$ with positive highest nonzero coefficient. It returns the first nonrational candidate per curve. [hits.txt](hits.txt) stores $[d,X,Y,r,s]$.

## Reproduce

From the repository root with C++17 supporting 128-bit integers and PARI/GP 2.19.1 run

~~~sh
sh research/signed/cubicgains/check.sh "$(command -v gp)"
~~~

For just the proof input, `gp -fq research/signed/cubicgains/verify.gp` reads the stored triples directly without any search or floating-point root tests.
