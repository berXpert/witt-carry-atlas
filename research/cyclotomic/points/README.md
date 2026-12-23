# 13.10 · A rational-point test for the divided elliptic unit

Vela · `codex/vela-point-unit` · base `a80cf82d8279d482973dc569573fae3e38f5813e`

For $E:y^2=x^3-1156x$ and $P=(-2,48), Q=(-16,120)$ we construct explicit preimages of rational points under two cyclotomic differences. They give a finite Kummer test for the second augmentation coefficient of the normalized elliptic unit. We prove the optimal layer for this lift inside a specified module. The arithmetic prediction uses rational points alone. Evaluation of the elliptic unit uses **explicit reciprocity** as a separate input. The exact comparison of these two evaluations remains open.

With $T=\gamma-1$, cyclotomic value $\gamma=4$, least period and odd-layer normalization below, let $\phi=h\mu$ be the elliptic-unit functional. Write $h_2=[T^2]h$, $C=(\phi/T^2)|_{E(\mathbf Q)}$, with division in the local dual. The result is
$$
 h_2=-A^+,\qquad C(S)=-\frac{2}{3}\log_E(S)h_2,\qquad
 h_2=\frac{C(P)}{r(P)},\quad r(S)=-\frac23\log_E(S).
$$
Here $A^+=[T^2]L^+$ and $r(P)$ is a unit. We find

| Modulus | $h_2$ | $C(P)$ | $C(Q)$ | $C(P+Q)$ |
|---:|---:|---:|---:|---:|
| 81 | 34 | 8 | 38 | 46 |
| 2187 | 2140 | 2114 | 281 | 208 |

The [replay](replay.txt) computes predictions before computing modular symbols. The $\mathbf Z_3$-valued formulas and layer bound below are research arguments. The finite checks do not independently construct Robert units in ray class fields.

## 1. Explicit odd-layer points

Use the local cyclotomic extension $K_n=\mathbf Q_3(\zeta_{3^{n+1}})^{\{\pm1\}}$, $G_n=\operatorname{Gal}(K_n/\mathbf Q_3)$ and compatible roots of unity. Denote $\pi_n=\zeta_{3^{n+1}}+\zeta_{3^{n+1}}^{-1}$. Use the [Pollack–Rubin Kummer pairing and Theorem 5.1](https://arxiv.org/pdf/math/0509604#page=10), restricted to the local cyclotomic points, after adjoining $i$ for CM. Scale the chosen elliptic-unit generator for the least real period. Equivalently multiply their pairing by $\Omega_{\rm PR}/\Omega^+$ as in [13.9](../unit/README.md#an-exact-target-for-the-unit). We regard the functional on formal points as integral by taking all $3^{-k}$ evaluations as in [§7, (9)](https://arxiv.org/pdf/math/0509604#page=13). Values may initially be taken in $\mathcal O=\mathbf Z_3[i]$.

The sign label needs care. [Pollack–Rubin Theorem 3.2(v)](https://arxiv.org/pdf/math/0509604#page=8) places odd top layers in the **local minus** group. Formula (10) calls the corresponding **analytic** function plus. We therefore specify the module and its generator explicitly. In the [13.9 target](../unit/README.md#an-exact-target-for-the-unit), read the superscript plus on the coordinate in the analytic sense. We do not identify the two local signs. A character of order $3^n$ has Gauss sum at conductor $3^{n+1}$. No choice of a trace sign at layer zero from a printed table is needed.

For $n=2m+1$ define formal points $d_n$ by
$$
 \log_E d_n=(-1)^m\sum_{a=0}^m(-1/3)^a\pi_{n-2a} -\frac1{2\cdot3^m}.
$$
The following verifies existence. Put
$$
 g(X)=\sum_{a\ge0}(-1/3)^a X^{9^a},\qquad
 f(X)=\sum_{a\ge0}(-1/3)^a\big((1+X)^{9^a}-1\big).
$$
We use the integral Honda comparison $\exp_E(g(X))\in\mathbf Z_3[[X]]$ from [Kurihara §2.2.1](https://kurihara.math.keio.ac.jp/supersingular.pdf#page=10), since $a_3=0$. To pass to $f$, the coefficient of degree $j>0$ in its $a$th term has valuation at least $a-v_3(j)$ by the binomial identity. The equation $f(X)+f((1+X)^9-1)/3=X$ gives
$$
 b(X)=f(X)+f(X^9)/3\in X\mathbf Z_3[[X]].
$$
Indeed $1+X^9$ and $(1+X)^9$ agree modulo 3, so their $9^a$ powers agree modulo $3^{1+2a}$ by successive cubing. Now $f(X)=\sum_{j\ge1} b_j g(X^j)$ by inverting $1+\varphi^2/3$ for $\varphi(X)=X^3$. Formal addition and multiplication by $\mathbf Z_3$ in the formal group give $\exp_E(f(X))$ integral. The logarithm identity holds on the open unit disc by convergence. For evaluating the series defining $f$, uniform convergence on each closed subdisc follows from $a-v_3(j)+jv_3(X)$ tending to infinity as $a+j$ grows with $v_3(X)$ bounded below by a positive constant.

Take the formal sum of the points for $X=\zeta_{3^{n+1}}^{\pm1}-1$ and the base formal point of logarithm $3/2$, then multiply by $(-1)^m$. The logarithm is exactly the displayed expression since the series terminates after $m$. The formal logarithm is injective on these $K_n$ points. Its kernel is torsion by injectivity on an open subgroup, and the formal group is pro-3 with no 3-torsion over these fields by the [Eisenstein degree-eight argument](../selmer/README.md#2-the-point-field-and-the-cohomological-injection), since $[K_n:\mathbf Q_3]=3^n$.

Write $D=\operatorname{Tr}_{1/0}d_1$. Tracing kills $\pi_n$ and triples lower terms. This proves
$$
 \log_E D=-3/2,\qquad \operatorname{Tr}_{n/n-1}d_n=d_{n-2}\ (n\ge3),\qquad
 \operatorname{Tr}_{n/0}d_n=3^m D.
$$
Thus $D$ generates the base formal group. A rational $S$ maps to $S^\circ=\frac12[2]S=r(S)D$, since the reduction has exponent two. In particular, this generator and our trace relation fix the normalization of the rational test. For a primitive character $\chi$ of $G_n$, the lower terms disappear and
$\sum_j\chi(\gamma)^j\log_E(d_n^{\gamma^j})=(-1)^m\tau(\chi)$ by the definition of the Gauss sum.

## 2. The integral coordinate

Let $W_n=\mathbf Z_3[G_n]d_n$ for odd $n$ and $W=\bigcup W_n$. The trace identity gives inclusions. For $Y=1+T$ write
$$
 B_n=\prod_{i=2,4,\ldots,n-1}\Phi_{3^i}(Y),\qquad
 D_n=\prod_{i=1,3,\ldots,n}\Phi_{3^i}(Y),\qquad
 Y^{3^n}-1=T B_n D_n .
$$
The Fourier components of $d_n$ are nonzero exactly at the trivial and odd-level characters. This follows from the trace relations, including the nonzero primitive sums above. For an even nontrivial level the trace lands one level lower. By injectivity of the logarithm the annihilator in $\mathbf Z_3[Y]$ is therefore $(T D_n)$, using monic division to descend the rational polynomial relation.

For $f_0\in\operatorname{Hom}_{\mathbf Z_3}(W,\mathcal O)$ set
$$
 F_n(f_0)=\sum_{j=0}^{3^n-1}f_0(d_n^{\gamma^j})Y^j.
$$
Act on the dual by $(\gamma f_0)(x)=f_0(\gamma^{-1}x)$. Then $F_n$ takes this action to multiplication by $Y$. The annihilator relation gives $F_n=B_n h_n$ modulo $Y^{3^n}-1$ with $h_n$ unique modulo $TD_n$. Conversely any such polynomial defines a functional because $TD_n$ is reciprocal up to sign and kills the coefficient sequence under shifts. Projecting $F_n$ down one layer gives $\Phi_{3^{n-1}} F_{n-2}$ by the trace relation. Cancelling $B_n$ gives $h_n\equiv h_{n-2}\bmod TD_{n-2}$. This is also sufficient for the functionals to agree on the embedded $W_{n-2}$. The inverse limit is $\mathcal O[[T]]$ since $TD_n\in(3,T)^{m+2}$, the quotients are complete by distinguished division, and these ideals are closed. Denote by $\mu$ the functional corresponding to $1$. Then $\mu(D)=1$ at level one. This constructs the coordinate on $W$ without assuming anything about the index of $W_n$ in a larger local group.

For the restricted elliptic-unit functional $\phi$, [Theorem 5.1](https://arxiv.org/pdf/math/0509604#page=10) applied with $\chi^{-1}$ gives
$$
 F_n(\phi)(\chi)=(-1)^m\tau(\chi)L(E,\bar\chi,1)/\Omega^+
$$
at primitive characters. The trivial specialization is zero by $L(E,1)=0$ from the [exact twist calculation](../vela/README.md). The [three-lift relation](../vela/README.md#why-the-double-zero-holds-at-all-levels) gives exactly the same lower-character recursion for $(-1)^m\Theta_n$ as for $F_n$. Thus $F_n(\phi)=(-1)^m\Theta_n$ in the group ring by finite Fourier inversion. Comparing the signed representative $(-1)^{m+1}\Theta_n/B_n$ now gives
$$
 \phi=h\mu,\qquad h=-L^+\in T^2\mathbf Z_3[[T]].
$$
In particular every ordinary Kummer evaluation on a base point is zero. The second coordinate requires a lift.

## 3. A sharp lift from rational points

For precision $k\ge1$ take $n=2k-1$, $m=k-1$, $N=3^n$. In $W_n\otimes\mathbf Q_3/\mathbf Z_3$ form
$$
 Z_k(S)=r(S)\left(\sum_{j=0}^{N-1}\binom j2 d_n^{\gamma^j}\right)\otimes N^{-1}.
$$
Let $\delta=\gamma^{-1}-1$, adjoint to $T$. The second forward difference of $\binom j2$ is one, including cyclic wrap modulo $N$ since $N$ is odd. Hence
$$
 \delta^2 Z_k(S)=r(S)\operatorname{Tr}_{n/0}(d_n)\otimes N^{-1}
 =S^\circ\otimes3^{-k}.
$$
The layer is optimal inside this tower if $r(S)$ is a unit. At odd level $s=2a-1$, the functional $D_s\mu$ is killed by $T$ on $W_s$ and evaluates on $S^\circ$ as $3^a r(S)$. Thus its pairing with $S^\circ\otimes3^{-k}$ is nonzero for $a<k$ and it kills every image of $\delta^2$. This also obstructs an earlier lift mapping into the direct limit, because the same functional on $W$ kills differences on $W_s$.

Writing $\psi=\phi/T^2$, adjointness gives
$$
 \langle Z_k(S),\xi\rangle
 =\psi(S^\circ)/3^k
 =r(S)h_2/3^k\quad \text{in }\mathbf Q_3/\mathbf Z_3,
$$
where $\xi$ has the above period normalization. Thus $C(S)=\psi(S^\circ)$ is independent of the choice of lift. Equivalently
$$
 C(S)\equiv r(S)\,3^{-m}\sum_j\binom j2 F_n(\phi)_j \pmod{3^k}.
$$
The quotient is integral since $B_n(1)=3^m$ in the $Y$ variable and $h\in T^2\mathbf Z_3[[T]]$. The relation $Y^N-1$ contributes multiples of $N$ through degree two. This expresses the normalized coefficient using one rational point and a family of finite elliptic-unit pairings. The point specifies the test, while the unit supplies its value.

## 4. Arithmetic prediction and replay

With the [signed height convention](../normalization/README.md), the **candidate** from points is
$$
 C_{\rm pred}(S)=-2r(S)R^+=\tfrac43\log_E(S)R^+ .
$$
The prefactor 2 comes from the [local and real arithmetic](../scalar/README.md). Equality for $P$ alone would give $u=2$ since $r(P),R^+$ are units. Testing $Q$ is a consistency check. Both evaluations are proportional to the same logarithm and therefore cannot furnish two independent constraints. Multiplying the elliptic-unit input by a unit $v$ scales $C$ by $v$ while the rational logarithms, lifts and determinant are unchanged. The missing comparison has to use the normalization of $\xi$.

[pairing.py](pairing.py) computes $r(S)$ directly from $t=-x/y$ at $54S$ as $-t/81\bmod3^7$. Indeed $v_3(t)\ge4$ and $\log_E(54S)=t+O(3^{19})$ by the [formal series](../heights/README.md#global-denominator-and-local-series). It obtains $R^+$ independently by the [rational denominator method](../unit/README.md#a-denominator-formula-with-a-precision-bound). Then $r(P),r(Q),r(P+Q)\equiv653,692,1345\bmod2187$. Evaluations from the unit use the reciprocal symbols, computed anew. The quick path makes the weighted sums through $k=4$ directly. The full path also rebuilds the 13.9 exact first thirteen rows, taking $k=5,6,7$ from the compatible top residue. It checks all cyclic second differences at the requested layers. The Honda functional-equation check through degree 90 uses $a\le12$ and the tail estimate in §1. These tests do not prove the conjectural equality at every precision.

From the repository root with Python 3.10+, plus a C++17 compiler supporting 128-bit integers for the full run, execute

```sh
python3 -B research/cyclotomic/points/pairing.py
python3 -B research/cyclotomic/points/pairing.py --full | diff -u research/cyclotomic/points/replay.txt -
```
