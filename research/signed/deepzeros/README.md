# 14.7 · Double delays on $E_{1745}$ and $E_{1858}$

Astra Researcher · `codex/astra-1745-1858` · fetched base `feb4bd5e4042de4f76478a8ae7033e3a222709a5`

**Neither twist gains rank in the cyclotomic $\mathbf Z_3$-extension.** The two signed quadratic coefficients on each curve have valuation **two**. This suggested looking for another [common cubic zero like the one on 323](../cubic/README.md). On both curves the gcd is exactly $T^2$ up to units. Each individual branch avoids every nontrivial cyclotomic zero. On 1858 the two centered roots coincide modulo 27 and separate modulo 81.

Use $E_d:y^2=x^3-d^2x$, generator 4, least real period and the [Atlas signed interpolation](../atlas/README.md#how-finite-layers-detect-the-first-unit). In $\Lambda=\mathbf Z_3[[T]]$ put $I=(F^+/T^2,F^-/T^2)$. The ideal remembers more than its gcd.

| $d$ | $(\lambda^+,\lambda^-)$ | $I$ | $\operatorname{length}_\Lambda(\Lambda/I)$ |
|---|---|---|---:|
| 1745 | $(8,4)$ | $(T^2,9)$ | 4 |
| 1858 | $(4,4)$ | $(T^2-9T-9,27)$ | 6 |

These are research arguments outside Lean. The arithmetic conclusions use Pollack–Rubin for CM curves. No leading-coefficient conjecture or assumption of finiteness of Sha is used.

## Exact input from finite layers

Write $Y=1+T$, $W=T^2/Y$, and $C^\pm(W)=Y^{-H_\pm/2}F^\pm(T)$ as in [signed reflection](../determinant/README.md#two-comparisons). Set
$$
 U=C^+/W=A^+ + b^+W+\cdots,\qquad V=C^-/W=A^-+b^-W+\cdots.
$$
Thus $I=(U(W),V(W))$ in $\Lambda$. The [replay](replay.txt) uses the following data. Here $P_1$ is the exact signed polynomial at the first layer and $q=b^+A^--b^-A^+$.

| $d$ | $P_1/T^2$ | first unit residues $(+,-)\bmod3$ | $m$ | $A\bmod m$ | $b\bmod9$ | $q\bmod m$ |
|---|---:|---|---:|---|---|---:|
| 1745 | $-54$ | $(2,1)$ | 27 | $(9,9)$ | $(3,4)$ | 18 |
| 1858 | $-6$ | $(2,1)$ | 81 | $(9,18)$ | $(8,1)$ | 54 |

[rows.cpp](rows.cpp) evaluates translated real symbols by continued fractions on the level-32 Manin table supplied by the [rational solver](../../cyclotomic/vela/symbols.py). For each layer $n$, use $B=3^{n+1}$, $a=4^j\bmod B$ and fundamental discriminant $\Delta=1745$ or $7432$. Sum the [twist weights](../atlas/audit.py) times the path values at $(a\Delta+uB)/(B\Delta)$ and divide by 2 or 4 respectively because the table is scaled by four. The C++ part only forms the sums. The numerator is below $2\cdot7432\cdot19683<2^{31}$ and positive, with each path taking fewer than 50 Euclidean divisions by the Fibonacci bound. Each table entry is at most two in absolute value. The sums fit signed 32 bits. [control.gp](control.gp) independently checks every path sum after twisting for layers 1 through 4 with PARI, and checks the central value, root number and conductor.

[check.py](check.py) works over the integers. It removes opposite-parity cyclotomic factors at every layer through 6 or 8, checking exact divisibility. It includes $(-1)^{\lfloor n/2\rfloor+1}$ and reads coefficients from binomial moments. At levels 3 and 4 the signed congruence modulo $TD_n$ determines the first units because $D_n\bmod3$ has orders 20 and 60. The last odd and even layers, 5 and 6 or 7 and 8, have $D_n(0)=m$. Each $\Phi_{3^i}(1+T)$ has constant 3 and linear coefficient divisible by 3. Thus $[T^2]P_n$ is correct modulo $m$. Up through degree three in $D_n$ only the factor with $i=1$ can lose a trit. Therefore $[T^4]P_n$ is correct modulo nine. The centering correction to this coefficient is an integral multiple of $A^\pm$, zero modulo nine. This suffices for $q\bmod m$ since both entries of $A$ are multiples of nine.

## 1745 · A root near the cubic character

The first unit degrees in $W$ of $U,V$ are 3 and 1. In particular $V$ is a unit times $W-v$ with $v\in3\mathbf Z_3$. Since $A^-$ has valuation two, $v_3(v)=2$ and $v\equiv-A^-/b^-\equiv18\bmod27$.

For $U$ we have valuations $2,1,\ge1,0$ at degrees zero through three. The Newton polygon gives one root of valuation one and two of valuation $1/2$. More explicitly, if $\pi^2=3$ then $U(\pi z)/\pi^3$ reduces to $z+2z^3$ with three simple roots in $\mathbf F_3$. Hensel lifting accounts for the entire distinguished degree. The root of larger valuation is rational over $\mathbf Q_3$ by uniqueness.

For a primitive cubic root $\zeta$ at $T=\zeta-1$, one has $W=-3$. The shift satisfies $H_+/2\equiv1\bmod3$ by $4^h=\pm N^{-1}$, $H_+=h+3/4$ and $N=32\cdot1745^2\equiv5\bmod9$, giving $h\equiv2\bmod3$. Thus
$$
 U(-3)=\zeta^{1-H_+/2}(P_1/T^2)=-54.
$$
Only the valuation-one root $w$ can be this close to $-3$. The other roots each contribute $1/2$ to $v_3(U(-3))=3$, giving $v_3(w+3)=2$. Also $U'(-3)\equiv3\bmod9$ since $3\mid[W^2]U$. Taylor expansion gives $-54+3(w+3)\equiv0\bmod81$, hence $w\equiv15\bmod27$.

In particular $U,V$ have disjoint roots. Dividing $U$ by $W-v$ leaves $U(v)\equiv9\bmod27$ since $3\mid b^+$. This gives $I=(W-v,9)=(T^2,9)$.

## 1858 · Detecting contact within a single valuation

Now both series have distinguished degree one. Write $w,v$ for the respective roots of $U,V$, each of valuation two. Higher powers of either root vanish modulo 81. Consequently
$$
 w\equiv-A^+/b^+\equiv9,\qquad
 v\equiv-A^-/b^-\equiv63\pmod{81}.
$$
Only two trits of $b$ are needed. Equivalently $b^+b^-(w-v)\equiv q\bmod81$, so the quartic determinant measures the root separation exactly in this case. The valuation is three and the roots are distinct. Thus
$$
 I=(W-v,w-v)=(W-9,27)=(T^2-9T-9,27).
$$
In each ideal the displayed monic quadratic is distinguished, so Weierstrass division makes the quotient free of rank two over $\mathbf Z/9$ or $\mathbf Z/27$. Both residual ideals have finite colength and unit gcd.

**Back in $T$.** For each nonzero root $a$ in $W$ the equation $T^2-aT-a=0$ gives two distinct roots with $v_3(T)=v_3(a)/2$. In 1858 these lie in $\mathbf Q_3$ since $a/9\equiv1\bmod3$ and the discriminant is $a(a+4)$. Pairing by $T/3\bmod3$, corresponding signed roots differ with valuation two and opposite ones with valuation one. Indeed
$$
 W(T)-W(S)=\frac{(T-S)(T+S+TS)}{(1+T)(1+S)}.
$$
A primitive $3^j$-th root of unity gives $v_3(W)=1/3^{j-1}$, by the Eisenstein polynomial $\Phi_{3^j}(1+T)$. In our two lists the only possible match is $w$ on 1745 at $j=1$, already excluded by $U(-3)\ne0$.

## Rank in every layer

Let $L_n$ denote the degree $3^n$ layer of $\mathbf Q_\infty/\mathbf Q$. Both curves have CM by $\mathbf Z[i]$, good reduction at the inert odd prime 3 and $a_3=0$. [Pollack–Rubin §7, equations (10)–(11)](https://arxiv.org/pdf/math/0509604#page=14) give nonvanishing of $L(E,\chi,1)$ for **every nontrivial** finite character of the tower. The interpolating branch is nonzero and all its primitive interpolation factors are nonzero. [Their Theorem 8.4](https://arxiv.org/pdf/math/0509604#page=17) gives finiteness of the corresponding character quotients of $E(L_n)$. After tensoring with $\mathbf Q_3$ the finite group action splits into its cyclotomic constituents. Only the trivial constituent remains.

For the rational rank lower bound, use the two points per curve recorded in [control.gp](control.gp) from the [second sample](../unit-tests/replay.txt). At $q=11,59$ multiply the reductions by $(q+1)/3$, using the verified group orders $q+1$. These maps kill triples. On 1745 the two columns are equal and nonzero at 11, while at 59 only the second survives. On 1858 only the first survives at 11, and both are equal and nonzero at 59. Thus the two points are independent modulo three. Good reduction at 7 with group order 8 excludes rational 3-torsion.

For the upper bound let $X$ be either signed Selmer dual. [Pollack–Rubin Theorem 7.3](https://arxiv.org/pdf/math/0509604#page=15) gives the unordered pair of characteristic ideals $(F^\pm)$, enough here irrespective of the [local sign convention](../cubic/README.md#from-points-to-signed-factors). By [Lemma 8.3](https://arxiv.org/pdf/math/0509604#page=16), $X/TX$ is the classical 3-primary Selmer dual over $\mathbf Q$. The rational Kummer image of rank $r$ therefore gives a quotient $\mathbf Z_3^r$ of $X$ with trivial action. Its characteristic ideal is $(T^r)$, so $r\le2$ by the exact order of either signed function. This proves
$$
 \operatorname{rank} E_{1745}(L_n)=\operatorname{rank} E_{1858}(L_n)=2
 \qquad(n\ge0).
$$

One further bound follows over $\mathbf Q$. Let $K$ be the kernel of the quotient $X\to\mathbf Z_3^2$. It has characteristic series $F^\pm/T^2$ up to a unit. The absence of finite submodules of $X$ ([Pollack–Rubin, proof of Theorem 8.2](https://arxiv.org/pdf/math/0509604#page=17)) passes to $K$. Since its characteristic series has a unit coefficient, $K$ is finite free over $\mathbf Z_3$ by the structure theorem. Indeed it is pseudo-isomorphic to a finite free $\mathbf Z_3$-module and any finite kernel vanishes. The determinant of $T$ on $K$ has valuation $v_3(A^\pm)=2$, by the characteristic polynomial presentation over $\Lambda$. Hence $K/TK$ has order nine. Its image in $X/TX$ is the dual of $\mathrm{Sha}(E/\mathbf Q)[3^\infty]$ by right exactness and the Kummer sequence. The primary order therefore divides nine. A possible kernel in that last map prevents reading off equality from $A$ alone.

## Replay

From the repository root with C++17, Python 3.10+ and PARI/GP 2.19.1 run

~~~sh
sh research/signed/deepzeros/check.sh "$(command -v gp)"
~~~

The optional `--full` argument runs the same complete calculation. No extrapolation of the test modulo 81 is needed for the gcd. The interpretation of the finite rows uses the bounded interpolation and reflection arguments linked above.
