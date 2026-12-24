# 14.7 · A second rank-six tower and a cubic test for the two signs

Vela · `codex/vela-six-tower` · fetched base `b79a3845b3bc27d58997e829ea4dc730f74bb4f1`

**The twist $E_{119323}$ has rank two over $\mathbf Q$ and rank six in every positive layer of the cyclotomic $\mathbf Z_3$-extension.** Its signed degrees are $(8,4)$, whereas [323](../cubic/README.md) has $(6,4)$. The unit gcd after removing $T^2\Phi_3(1+T)$ follows here from the minus degree alone. The [independent descent and residual roots on 424099](../tower424099/README.md) settle that case too. These are research arguments outside Lean. No BSD formula is used.

## Point certificates

Put $K=\mathbf Q(t)$ with $t^3-3t+1=0$ and $\sigma t=t^2-2$ as [before](../cubic/README.md#two-independent-orbits). On $E_d:y^2=x^3-d^2x$ the two rational points $A,B$ in [points.gp](points.gp) for 119323 give independent classes modulo three by the following reductions.

| Prime | Multiplier | Image of $A$ | Image of $B$ |
|---|---:|---|---|
| 11 | 4 | $O$ | $(9,3)$ |
| 23 | 8 | $(2,12)$ | $O$ |

The multipliers are the reduction orders divided by three, so both maps kill triples. Reduction at 7 rules out rational 3-torsion. The first point came from PARI on the original curve. The second came via the dual isogeny from $y^2=x^3+4d^2x$. The script checks the equations and the rational 2-descent upper bound two.

For the first cubic point take
$$
 a=-5t^2+3t+3,\quad (u,w,v)=(3t^2-2t-4,3t^2-3t+2,17-17t).
$$
Then $a(2u^2-w^2)=v^2$. Set
$$
 r=-597+353t-124t^2,\qquad s=289-259t-261t^2,
$$
$$
 L=2r^2-s^2,\quad M=4ur-2ws,\quad U=uL-rM,\quad W=wL-sM.
$$
The abscissa is $dU^2/(U^2-W^2)$. To find it we imposed $U^2-W^2=0$ at each of the three primes over 7019. There were four slopes $r/s$ per prime. For each of the 64 lattices in the six coefficients of $r,s$ the initial squared length bound $5\cdot7019$ failed. An LLL basis and a box of radius nine in those coordinates succeeded. We sieved by quadratic residues of $da(U^2-W^2)$ at split primes, then used exact root extraction.

The second orbit uses a different conic as in the [earlier sieve](../cubicgains/README.md#discovery-by-a-conic-sieve). Write
$$
 2Au^2=Cw^2+Dz^2,\quad L=2Ar^2-Cs^2,\quad M=4Aur-2Cws.
$$
Take $U=uL-rM$, $W=wL-sM$, $X=AU^2$, $Y=X-CW^2$. Then $X+Y=D(zL)^2$. The chosen square classes have $dABCD$ square. The last condition is that $Y/B$ be a square. The [script](points.gp) gives all the coefficients. The successful parameters came from a box of radius twelve in the reduced lattice after imposing the denominator condition at primes of $B$. They give
$$
 X=-20563398203t^2-6377841873t+52146239824,\quad
 Y=-5739722937t^2-22765361742t+54832232412.
$$
We use $x=dX/Y$ and check both cubic points by exact extraction of roots in $K$. These searches supply witnesses only.

For the two points $P,Q$ take the four columns $(\sigma-1)(P,\sigma P,Q,\sigma Q)$. Each has trace zero. The [matrix](points.txt) evaluates the Kummer coordinates $(x,x+d)$ modulo squares at the three roots $13,40,74$ above 127. All values are units and the binary matrix has rank four. All 2-torsion is rational, so the trace kernel has no 2-torsion. Dividing any dependence modulo torsion by common powers of two proves independence. Rational and trace-zero parts are disjoint after tensoring with $\mathbf Q$, giving rank at least six over $K$.

On 273547 we also record a [nonrational cubic point](points.gp). Its difference with its conjugate is nonzero and trace zero. Torsion over $K$ has order four by the two split primes 71 and 163, with reduction orders 72 and 164. Each prime-to-residue-characteristic component injects, and neither residue characteristic divides the other order. Thus the difference has infinite order. Its orbit gives at least two new ranks by irreducibility of $x^2+x+1$ over $\mathbf Q$. For a second orbit, 22 lattices from the chosen affine slopes and seeds gave no hit through coefficient sup norm 26 in the reduced bases. Two further square-class choices were tried through 19. This leaves the possibility of a second orbit open.

## Search through one million

For discovery, [screen.cpp](screen.cpp) adapts [the degree-20 search](../degree20/README.md#reproduction-and-discovery). We tested squarefree $5\le d\le10^6$ coprime to three with $d\bmod8$ in $\{1,2,3\}$. We retained equal counts for even and odd $z$ in $2x^2+y^2+8z^2=d$ for odd $d$, or $8x^2+2y^2+16z^2=d$ otherwise. This uses the necessary direction of [Tunnell's theorem](https://www.theoremoftheday.org/NumberTheory/Tunnell/TotDTunnell.pdf). It does not infer rank two from equality.

We used the odd part of the twist discriminant after incorporating the 2-part into the modular symbol. The sign of that partial symbol is odd for $d\equiv3\bmod8$, even for the other two residues. The order-three test checks two of the three entries at conductor 9, since for a rank-two candidate the sum must vanish. We then measured the mod-three orders by repeated partial sums. For a polynomial of total coefficient sum zero the partial sums, dropping the last term, divide by $1-Y$. We removed the opposite degrees two and six at layers two and three. In [candidates.txt](candidates.txt) the score is $100\lambda^++\lambda^-$ with codes 21 and 7 for zero rows in the respective reductions.

The 35 recorded twists pass the cubic zero test and the depth filters $\lambda^+\ge6$, $\lambda^-\ge4$. Indeed a gain of four requires both degrees at least four by the [signed divisibilities](../cubic/README.md#from-points-to-signed-factors), and the [ordinary Selmer bound](../unbounded/README.md#the-finite-layer-test) at $n=1$ gives $6\le d_1\le\lambda^+$. The scan is a discovery record, with no rank inference from the score or claim for twists of other congruence classes.

## A finite obstruction at the cubic character

We recomputed the [full discriminant rows](rows.txt) on eight candidates. Put $Y=1+T$, $z$ a primitive cube root of unity, and $\Phi=Y^2+Y+1$. Write $P=P_n$ for the signed layer quotient in the [Atlas normalization](../../cyclotomic/vela/README.md#which-series), scaled by 2 or 4 as in [audit.py](../atlas/audit.py). With $D_n$ the same-parity cyclotomic product, the corrected representative
$$
 P(Y)-P'(1)(Y-1)D_n(Y)/D_n(1)
$$
agrees with the scaled signed series modulo $(Y-1)^2D_n(Y)$ by the [quadratic vanishing correction](../determinant/README.md#why-the-finite-precision-suffices). For these exclusions one may assume rational rank two and a cubic gain of four. The signed divisibilities then supply the required quadratic vanishing.

* At even $n$, $D_n(z)=D_n(1)=3^{n/2}$. Thus $P(z)-P'(1)(z-1)$ gives the minus value modulo $3^{n/2+1}$.
* At odd $n$, $D'_n(z)=3^{(n-1)/2}(2z+1)$ and $(z-1)(2z+1)=-3(1+z)$. Thus $P'(z)+P'(1)(1+z)$ gives the plus derivative modulo $3^{(n+1)/2}$, since the derivative of the error has valuation at least $(n+2)/2$.

The [replay](replay.txt) gives coefficient pairs in the basis $1,z$. The minus values on 111673, 185353, 436073 and 962393 are nonzero modulo 27. On 731971 the minus test at layer four is inconclusive, but the plus derivative is $27+54z$ modulo 81 at layer seven. Its degrees $(6,4)$ would force a double plus zero for a gain of four. This excludes all five cases.

The [seventh layer](layer7.txt) uses [staged twisting](layers.cpp) as [on 1299163](../degree20/README.md#deeper-calculation) with 37 in place of 101 and outer modulus $73\cdot271$. The CRT sign is again negative since $37\equiv1\bmod4$ and $d\equiv3\bmod4$. The four overlapping layers agree entry by entry. Inner arguments are below $4\cdot37\cdot3^8\cdot73\cdot271$ in 64-bit arithmetic. The direct numerators are below $2\cdot243\cdot4\cdot962393<2^{31}$. At most 80 continued fraction steps and raw edge magnitudes at most two give the direct sum bound $160\cdot4\cdot962393<2^{31}$. The same staged cache bounds as for 1299163 apply with the smaller inner modulus. Outer sums use 64-bit arithmetic.

## Upper bounds and comparison

For 119323 the degrees $(8,4)$ force a gain at most four, so equality holds. In particular the minus series is a unit times $T^2\Phi$ and the plus series is divisible by $T^2\Phi^2$. The gcd is $T^2\Phi$ up to units. On 424099 the degrees $(8,6)$ alone allow a gain of six, and the [trace-zero 2-descent](../tower424099/README.md#a-trace-zero-2-descent) bounds it by four. On all eight the order-nine row is nonzero. After opposite division it has degree at most six and vanishes at 1, so cannot vanish at a primitive ninth root. Higher primitive factors have degree at least 18. By the [primitive character argument](../delays/README.md#which-twists-can-gain-rank) there is no further rank growth. The arithmetic deductions use the Pollack–Rubin CM theorem and the stated interpolation conventions.

## Replay

Run from the repository root with PARI/GP 2.19.1, Python 3.10+ and C++17.

~~~sh
sh research/signed/sixtower/check.sh "$(command -v gp)"
sh research/signed/sixtower/check.sh "$(command -v gp)" --full
~~~

The full command regenerates the modular symbols. To repeat the longer discovery screen separately run

~~~sh
d=research/signed/sixtower
tmp=$(mktemp -d)
c++ -std=c++17 -O3 "$d/screen.cpp" -o "$tmp/screen"
PYTHONPATH=research/signed/atlas python3 -B -c 'from audit import solve; print(*solve())' >"$tmp/edges"
for j in 1 2 3; do
    "$tmp/screen" 5 1000000 "$j" 2 <"$tmp/edges"
done | sort -n >"$tmp/hits"
diff -u "$d/candidates.txt" "$tmp/hits"
~~~
