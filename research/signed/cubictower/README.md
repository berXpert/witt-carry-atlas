# 14.7 · The four missing cubic orbits

Vela · `codex/vela-cubic-ranks` · fetched base `4dd8e7948cc4b2ebd8283d3804acb285fdaf1ed7`

**All four twists gain two ranks in the first layer and none thereafter.** For the original 74 curves the eventual ranks are now two on 69, four on these four and six on [323](../cubic/README.md). Thus a common signed zero beyond the origin would miss all four rank-four towers.

Take $E_d:y^2=x^3-d^2x$ and let $L_n$ be the degree $3^n$ layer of the cyclotomic $\mathbf Z_3$-extension of $\mathbf Q$. Put $K=L_1=\mathbf Q(t)$ with $t^3-3t+1=0$ and $\sigma t=t^2-2$. The lower bounds use exact point arithmetic alone. Upper bounds and Selmer conclusions use the cited signed theory. These are research arguments outside Lean.

| $d$ | $(\lambda^+,\lambda^-)$ | Rank over $\mathbf Q$ | Rank over $L_n$, $n\ge1$ | $\dim_{\mathbf F_3}\mathrm{Sha}(E_d/L_n)[3]$, $n=1,\ldots,5$ |
|---:|---:|---:|---:|---|
| 299 | (4,2) | 2 | 4 | 0, 0, 6, 18, 60 |
| 731 | (6,2) | 2 | 4 | 0, 0, 8, 18, 62 |
| 1073 | (4,2) | 2 | 4 | 0, 0, 6, 18, 60 |
| 1178 | (4,2) | 2 | 4 | 0, 0, 6, 18, 60 |

## Finding the point on 299

The [earlier search](../delays/README.md#which-twists-can-gain-rank) through squared bound 3000 failed. For [731, 1073 and 1178](../cubicgains/README.md) imposing a conic first gives short solutions. For 299 use two successive norm equations. Set
$$
 e=-t,\quad a=t^2+t-4,\quad b=a+1,\quad c=2a-3b,\quad h=4b-3a.
$$
Then $a^2-2b^2=h^2-2c^2=e$. For $w^2=e$ let $\delta=3t+(3t^2+2t-9)w$, of relative norm 23. Write
$$
 R+ws=\delta(u+wv)^2,\qquad r=(R-hs)/c,
$$
$$
 m=c(r^2+2s^2)+2hrs,\qquad l=b(r^2+2s^2)+2ars.
$$
Now $cm=R^2-es^2=23(u^2-ev^2)^2$. Taking norms in the other identity
$$
 m+(3+2\sqrt2)l=2(a+b\sqrt2)(r+s\sqrt2)^2
$$
gives $m^2+6ml+l^2=4e(r^2-2s^2)^2$. Thus for $d=299$,
$$
 x=d\frac{(l+m)^2}{4lm},\quad
 x-d=d\frac{(l-m)^2}{4lm},\quad
 x+d=de\frac{(r^2-2s^2)^2}{lm}.
$$
Away from zeros and poles the required square class of $x(x-d)(x+d)$ is $de\,lm$, equivalently $13ecl$ by the first norm.

Since 13 is inert and $ec$ is a unit there, search the integral branch with $v$ a unit modulo 13. We need $l(u/v,1)=0$ in $\mathbf F_{13^3}$. There are two slopes $\rho$. Each congruence $u\equiv\rho v$ defines an index-$13^3$ lattice in six integer coordinates. [lattices.gp](lattices.gp) enumerates through squared Euclidean length 150 in the power basis, 7,952 vectors up to sign across the two lattices. The norm-square sieve and exact square-root test leave [one hit](search.txt), with
$$
 u=7-3t^2,\qquad v=7t^2-3t.
$$
This replay restricts to the successful norm branch. It gives no completeness result for other branches or twists.

## Certifying the ranks

[points.txt](points.txt) stores $[d,A,B,C]$ with coordinates in increasing powers of $t$. The identities
$$
 C^2=dAB(A^2-B^2),\qquad P=(dA/B,dC/B^2)
$$
can be checked by multiplication in $\mathbf Z[t]/(t^3-3t+1)$. For 299 take $A=(m+l)^2$, $B=4lm$. For the other three use the [conic hits](../cubicgains/hits.txt). [points.gp](points.gp) supplies $C$. The separate [integer check](proof.py) uses neither PARI nor the point searches.

For independence apply the full 2-descent map $(x,x+d)$ modulo squares. At $(0,0)$ and $(d,0)$ use $(-1,d)$ and $(d,2d)$, respectively, by the usual product of differences at a zero coordinate. Take these two torsion points, the two archived rational points from the [first](../quartic/replay.txt) or [second](../unit-tests/replay.txt) sample, then $P,\sigma P$. At primes $p\equiv\pm1\bmod9$ each simple root of the cubic gives an embedding into $\mathbf Q_p$ by Hensel lifting. For unit coordinates test nonsquareness in the residue field. The [six rows per curve](proof.txt) list $p$, the root, coordinate 0 or 1 and the six bits in column order. Each matrix has rank six over $\mathbf F_2$, proving rank at least four since the 2-torsion dimension is two.

For the upper bound apply the [two signed divisibilities](../cubic/README.md#from-points-to-signed-factors) under the Pollack–Rubin CM main theorem. A cubic gain $2m>0$ requires factors $T^2\Phi^m$ and $T^2\Phi^{m-1}$ in some order, with $\Phi=T^2+3T+3$. The minus degree two forces $m\le1$. The [primitive tests](../delays/README.md#which-twists-can-gain-rank) exclude every later gain and give the other 69 constant ranks. In particular the one extra orbit on each of the four curves forces a plus factor $\Phi$, while the minus series is $T^2$ times a unit.

For the last column apply the [finite Selmer formula](../unbounded/README.md#exact-formula-when-one-degree-is-two). Here the delayed sign is plus. Subtract four by the Kummer exact sequence since the tower has no 3-torsion. In particular the 3-primary Sha vanishes through $L_2$ on all four. [dimensions.py](dimensions.py) combines the archived degrees, primitive tests and point checks. These are theorem deductions, without a separate Selmer computation over each field or an order calculation for nonzero Sha.

## Independent checks on degree 20

The [two witnesses](../degree20/README.md) are outside the 74. On 1299163, [degree.gp](degree.gp) sums the full twist using PARI modular symbols and finds [degree 20 with trit 2](degree.txt). The cutoff is strict at $3^3-\deg\Phi_9=21$ by the $TD_3$ congruence. In particular degree 20 is visible.

For an independent rational rank lower bound on **1299163**, the search `ellrank(ellinit([4*d^2,0]),9)` on the 2-isogenous curve produced $(u,v)$ as in [rank.gp](rank.gp). Use
$$
 P=(-911525,883814640),\qquad Q=\left(\frac{v^2}{4u^2},\frac{v(u^2-4d^2)}{8u^2}\right).
$$
Project at 11 and 47 by multiplying by the local group order divided by three. [The images](rank.txt) are nonzero and satisfy $Q=-P$ and $Q=P$ respectively after projection. Thus the two classes are independent modulo three, and reduction at 7 excludes rational 3-torsion. The 2-descent upper bound is two. No saturation is needed. On **1208395** the PARI bounds are $[2,2]$ with one exhibited point. Additional searches with effort through 19 on the original curve and its three 2-isogenous neighbors did not produce a second independent point. The degree test itself is independent of that rank input.

At rational rank two the [two finite degrees](../unbounded/README.md#a-sharper-count-with-two-finite-degrees) give Sha 3-torsion dimensions $24,24,78$ for 1208395 and $22,22,78$ for 1299163 at $L_3,L_4,L_5$, respectively. Retaining both rational classes in the descent bound also gives dimension four at $L_2$ on 1299163. The [replay](dimensions.txt) illustrates why one needs the correct parity to detect a given delay. Establishing arbitrarily large excess across actual rank-two twists remains open.

## Replay

From the root with PARI/GP 2.19.1, Python 3.10+ and C++17 run

~~~sh
sh research/signed/cubictower/check.sh "$(command -v gp)"
sh research/signed/cubictower/check.sh "$(command -v gp)" --full
~~~

Both include the three parallel investigations. The full command adds the level-eleven comparison and the independent PARI degree check. The enclosing [Chapter 14 driver](../check.sh) also checks the archived inputs used here.
