# 14.9 · The odd local condition and 27th Hilbert symbols

Vela · `codex/vela-selmer-general` · fetched base `59d3c753c511d68fc396ecbdccfc2db5255bc7fb`

For each of $d=91,97$ we compute nine generators of $A_{\rm odd}[9]$ over the degree-nine layer at 3. We also give 36 tests of the corresponding cubic characters together with the 27th Kummer character of the rational class supported at 1297. These are the local inputs used by [the early-layer computation](../earlylayers/README.md). The identification with signed conditions uses the [signed block theorem](../selmertransport/README.md#a-signed-condition-with-unique-lifts). All arguments in this note are outside Lean.

## Descending the block

Keep $a,x_0,y_0,h$ from the [even calculation](../evensign/README.md#kummer-coordinates). Here put $W=\zeta_{81}+\zeta_{81}^{-1}$, $w=W^3-3W$, $t=w^3-3w$. In [odd.gp](odd.gp) the first two of these are called `w,t`. The field $\mathbf Q_3(a,W)$ has absolute ramification index 216 since $1+W$ has valuation $1/27$ and $a$ has valuation $5/8$. Use the formal parameter $z=(1+W)^4$. The normalized tangent is
$$
 (1+d^2z^4-d^4z^8)(1+hz)+(y_0-hx_0)z^3
$$
modulo cubes. Indeed $12/27-3/8>0$ and the error in solving $X^2-X=d^2z^4$ has valuation at least $48/27>3/2$.

Apply [unit elimination](../evensign/README.md#computing-modulo-cubes) with depths $1$ through $324$. For a given depth $k$ use $i=7k\bmod 8$, $j=17k\bmod 27$ and $a^i(1+W)^j 3^{(k-135i-8j)/216}$. These monomials have distinct depths modulo 216 for distinct pairs, so reading a single coefficient suffices. The last cube pivot is tested explicitly. Periodic reduction of rational coefficients modulo $9\mathbf Z_3$ changes no digit since the monomials before division are integral and $432>324$.

For $\sigma W=W^2-2$ fixing $a$, the orbit of the tangent has rank 19. The ordinary local group here is $A_{\rm odd}[21]+A_{\rm even}[7]$. Thus the powers 10 through 18 of $\sigma-1$ acting on this vector belong to the odd block and span its length-nine submodule. As in the even calculation these descend uniquely to the degree-nine layer. In $\mathbf Q_3(a,w)$ use the basis of principal units modulo cubes
$$
 u_k=1+a^i(1+w)^j 3^{(k-45i-8j)/72},\qquad
 i=5k\bmod8,\quad j=8k\bmod9,\quad 1\le k\le108,\quad 3\nmid k .
$$
The verifier checks rank 72 after restriction and solves all nine equalities there. [The vectors](vectors.txt) give the exponents in increasing $k$, with $d=91$ first, then 97, and decreasing length within each group.

## Reciprocity convention and precision

In [hilbert.gp](hilbert.gp) work over $M=\mathbf Q_3(a,w,I)$ with $I^2=-1$, unramified quadratic over $\mathbf Q_3(a,w)$. Use $\zeta+\zeta^{-1}=w$, $\zeta^9-\zeta^{-9}=I(a^4/d^2-108)/72$ for the chosen primitive 27th root. The probes $p_k$ replace $a$ by $Ia$ in $u_k$ for the 36 odd indices. The first column of each [probe table](probes.txt) gives the exponent of $\zeta$ for the action of arithmetic reciprocity at $p_k$ on a 27th root of $r(a)$, from the [91](../earlylayers/rational-hesse-91.txt) and [97](../earlylayers/rational-hesse-97.txt) witnesses. Columns two through ten give the exponents of $\zeta^9$ for the cube roots of the nine vectors in order.

We use [Brückner–Vostokov as stated by Benois, Theorem 1](https://www.math.u-bordeaux.fr/~dbenoua/Documents/vostokov-volume.pdf#page=7). A uniformizer is $\pi=a^5(1+w)^8/81$ of depth one. In the power basis in $\pi$, lift each unit to a polynomial $f(X)$ of constant term one by changing sign if necessary and adding a multiple of the Eisenstein polynomial. The sign is a 27th power. Write
$$
 g_f=Xf'/f,\quad h_f=\overline{g_f}(X^3),\qquad
 l_f=\tfrac13\log(f^3/\bar f(X^3)),
$$
where the bar conjugates the coefficients. For $f$ the probe and $b$ the evaluated unit we take the trace to $\mathbf Q_3$ of the constant term of
$$
 \frac{g_f l_b-l_f h_b}{\zeta(X)^{27}-1}.
$$
The additional $1/2$ term in the theorem contributes zero since the numerator has zero constant term. The trace is twice the real part.

Write the denominator $L+X^{108}H$ with $\deg L<108$. The script verifies $3\mid L$ and $H(0)$ a unit. Modulo 27, its reciprocal times $X^{324}$ equals
$$
 X^{216}/H-X^{108}L/H^2+L^2/H^3 .
$$
Hence only degrees through 324 contribute. Since $Xl_f'=g_f-h_f$ and $v_3(j)\le5$ for $1\le j\le324$, computing the latter difference modulo $3^8$ suffices even before division by $j$. For each probe the check against $b=\zeta$ gives $(1-N_{M/\mathbf Q_3}p_k)/27\bmod27$, fixing the sign independently via cyclotomic reciprocity. The cubic pairing matrix on the 36 odd $u_k$ has rank 36 and the signed columns have rank nine. The global argument only needs the resulting equations as necessary conditions.

## Replay

From the root with PARI/GP 2.19.1 run `sh research/signed/oddsign/check.sh /path/to/gp`. This regenerates the vectors and tests the Hilbert symbol tables against the saved rational inputs. Run [the global checks](../earlylayers/README.md#replay) as well to verify those inputs and the resulting dimensions.
