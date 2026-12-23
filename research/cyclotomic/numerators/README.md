# 13.11 · Computing the divided pairing from the regulator

Vela integration · `codex/vela-13-11` · fetched `fd73ce16bab64571479b93ccfae3dc4944597161` · [parallel investigations](../../HANDOFF.md)

For $E_{34}:y^2=x^3-1156x$ the rational points determine an explicit vector $U$ and a candidate pairing $G(S,U)$. The actual pairing is $G(S,K)$ for a normalized Kato derivative $K$ with the height sign fixed below. Both vectors are perpendicular to the same strict line. We can identify **which height must be computed independently** to prove $K=U$. We have verified $u\equiv2\bmod3^{54}$, twice the previous precision. The exact equality remains open.

## One vector in all three calculations

Keep the least real period, $\gamma\mapsto4$, $T=\gamma-1$, and the full rational basis $P=(-2,48),Q=(-16,120)$ modulo torsion. We use columns for points and covectors. From [the point calculation](../divided/README.md) take
$$
 e=\log_E/3,\quad H=B/3,\quad \lambda=\log_3(4)/3,\quad
 w=(e(Q),-e(P))^t,\quad q=H(w,w),\quad F\omega=3f\eta .
$$
Here $B$ is the polarized Bernardi height. Put
$$
 G=(H-3ee^t/f)/\lambda,\quad \rho=-2e,\quad
 d=\det G=R^+/2,\quad m=\rho^t\operatorname{adj}(G)\rho=4q/\lambda .
$$
Thus $d,m$ are units. The vector computed solely from rational points is
$$
 U=\lambda J=\frac8\lambda\operatorname{adj}(H)e
          =-4\operatorname{adj}(G)\rho .
$$
The last equality holds because adding a multiple of $ee^t$ changes the adjugate by a matrix killing $e$. In particular
$$
 GU=-4d\rho,\qquad e(U)=2m,\qquad G(U,U)=16dm .
$$
This is a construction of the proposed scale, using the [arithmetic prefactor](../scalar/README.md). It is independent of the elliptic unit.

**Identifying the actual first two equations.** Write $k$ for the normalized Kato derivative in [the reciprocity argument](../reciprocity/README.md), and let $K=\epsilon k$ where $\epsilon\in\{1,-1\}$ is its common height convention sign. Use the height comparison and the [generalized Rubin formula of Burns–Kurihara–Sano, Theorem 6.2(i)](https://kurihara.math.keio.ac.jp/bks4.pdf#page=42) with precisely the hypotheses, period adjustment and coefficient extension recorded there. For $a^2=-3$ one has $(1+1/a)/(1-1/a)=(1-a)/2$. Consequently
$$
 \lambda^{-1}(H+aee^t/f)(S,K)
    =\frac{e(S)}2\left[A^++3A^-+a(A^--A^+)\right] .
$$
This follows before assigning any proposed value to $u$. Taking the constant coefficient and subtracting three times the $a$ coefficient from the constant gives respectively
$$
 \boxed{\quad H(S,K)/\lambda=\widetilde C(S),\qquad
              G(S,K)=C^+(S).\quad}
$$
Here $\widetilde C$ uses the combined odd and even lift and $C^+$ is the original divided pairing. Their identification with the analytic expressions uses [Pollack–Rubin, Theorem 5.1](https://arxiv.org/pdf/math/0509604#page=10). This deduction gives $K=\lambda J_\xi$ directly under the stated comparisons, independently of the earlier projective argument. There is no identification of global Euler systems assumed here.

Write $X=(C^+(P),C^+(Q))^t$. The first two rows of the [bordered matrix](../orientation/README.md) now have an actual solution $(-K,1)$ because $X=GK$. Also $X=-2ud\rho$ by definition, so $K=(u/2)U$. The remaining row is
$$
 \boxed{G(K,K)=16dm.}
$$
Since $K$ and $U$ lie on the same line and $G(U,U)$ is a unit, the equation gives $u^2=4$. The known first trit selects 2. Equivalently it asks for $e(K)^2=4m^2$, or the local square $(8q/(\lambda e(P)))^2$ after dividing by $e(P)^2$. This is exactly the [finite Artin test](../reciprocity/README.md#a-finite-local-test-from-the-unit-itself). The sign of the height convention cancels. The [Lean criterion](../orientation/Orientation.lean) also allows primitive null relations at any unbounded set of precisions.

The remaining row cannot be inferred by substituting $U$ in the first two rows. That substitution would already assert $X=GU$. Scaling a putative generator by $1+3^{54}$ preserves all the recorded residues, orthogonality and the generated ideal, while changing the norm at the next trit. This does not preserve the exact interpolation law. A proof needs to use the normalization beyond the finite checks. The arithmetic target in [the local replay](../reciprocity/replay.txt) has been computed from points. We have no independent Artin evaluation on the twisted elliptic unit.

## A rational-coordinate formula and its next digit

Here is another approach to the same equality. It eliminates the sigma series, both 3-adic logarithms and Frobenius from the **finite test**. The proof of the test uses the height theory. Write $A=-1156$ in the curve equation. For $S=P,Q,P+Q$ let
$$
 x(2\cdot3^t S)=a_t^2/d_t^2,\qquad s_t=d_t/a_t .
$$
Signs of these integer square roots do not matter. The initial pairs are $(145,12),(353,60),(939905,114576)$ by duplication. Triplication gives
$$
 \begin{aligned}
 a_{t+1}&=a_t(a_t^8-6Aa_t^4d_t^4-3A^2d_t^8),\\
 d_{t+1}&=d_t(3a_t^8+6Aa_t^4d_t^4-A^2d_t^8).
 \end{aligned}
$$
These fractions stay reduced. Primes dividing $2A$ never divide $a_t$, and primes dividing just one of $a_t,d_t$ cannot divide both updated terms. At any other possible common prime put $v=a_t^4/(Ad_t^4)$. The two polynomials $v^2-6v-3,3v^2+6v-1$ would vanish, forcing $8(3v+1)=0$ and then $9(v^2-6v-3)=-8$, impossible. The recurrence also proves $v_3(d_t)=t+1$.

Put $n=2t+2$ and form the rational number
$$
 D_t(S)=\frac{(a_t^6-1)(4^{6\cdot9^t}+1)}
               {(a_t^6+1)(4^{6\cdot9^t}-1)} .
$$
The denominator has valuation $n$. Compute modulo $3^{2n+1}$ before division to keep $n+1$ digits. Set
$$
 V_t=4D_t(P)D_t(Q)-\big(D_t(P+Q)-D_t(P)-D_t(Q)\big)^2.
$$
For every $t\ge0$ the **arithmetic** congruence is
$$
 \boxed{16\det(H)/\lambda^2\equiv V_t+2\cdot3^n\pmod{3^{n+1}}.}
$$
Dropping the correction loses exactly one trit. For example $V_0\equiv20\bmod27$ whereas the corrected value is 11.

**Proof.** Define $b_t(S)=\log_3(a_t)/(2\cdot9^t\log_3(4))$. By [the formal height expansion](../unit/README.md#a-denominator-formula-with-a-precision-bound),
$\log_3(\sigma(2\cdot3^tS)/s_t)=O(3^{4t+3})$ up to harmless sign of the argument. The normalized height at this multiple therefore gives
$$
 H(S,S)/\lambda=b_t(S)+O(3^n).
$$
In particular $b_t$ is integral. The recurrence gives exactly
$$
 b_{t+1}-b_t=\frac{\log_3(1-6As_t^4-3A^2s_t^8)}
                       {2\cdot9^{t+1}\log_3(4)}
          \equiv -3^n\frac A\lambda (s_t/3^{t+1})^4
          \equiv 3^n\pmod{3^{n+1}},
$$
since $A\equiv-1,\lambda\equiv1$ and all three scaled $s_t$ are units. The approximation at $t+1$ has error divisible by $3^{n+2}$. Thus $H(S,S)/\lambda\equiv b_t(S)+3^n\bmod3^{n+1}$.

For $u_0=a_t^6$ and $v_0=4^{6\cdot9^t}$ we have $\log_3 u_0/\log_3 v_0=2b_t(S)$, and $u_0,v_0$ are 1 modulo $3^n$ by integrality and the log isometry. For $y$ in that disc the odd series in $(y-1)/(y+1)$ gives
$\log_3 y=2(y-1)/(y+1)+O(3^{3n-1})$.
Dividing the two approximations loses at most $n$ digits, so $D_t(S)\equiv2b_t(S)\bmod3^{n+1}$ because $n\ge2$. The cube in the sixth powers ensures this bound already at $t=0$.

The true triple $2H(S,S)/\lambda$ differs from the $D_t$ triple by $2\cdot3^n(1,1,1)$ at the stated precision. Modulo 3 both triples are $(0,2,0)$. For $V(x,y,z)=4xy-(z-x-y)^2$ the directional derivative along $(1,1,1)$ there is $2(x+y+z)\equiv1$. Higher powers of the increment vanish, and polarization gives $V(2H/\lambda)=16\det H/\lambda^2$. This proves the correction.

## An equivalent integer congruence

Let $M_j$ be the second binomial moment of the [integral twisted row](../unit/README.md#exact-symbols-through-conductor-4782969) at layer $j$. For $k=2t+3$ the analytic combination is $(-1)^k(M_{2k-1}+3M_{2k-2})/3^{k-1}$ modulo $3^k$. The even layer contributes one fewer digit before multiplication by 3. The desired scalar equality is therefore equivalent, under the signed comparison, to
$$
 (-1)^k(M_{2k-1}+3M_{2k-2})
 \equiv 3^{k-1}\big(V_t+2\cdot3^{k-1}\big)\pmod{3^{2k-1}}
$$
for unbounded $t$. This uses only integer recursions and inversion of units after the indicated divisions. The arithmetic transition just proved does **not** control the new modular-symbol moment. Proving this congruence uniformly is an alternative to the local Artin calculation.

## Reproduce

Run from the repository root with Python 3.10+ and the pinned Lean 4.30.0 toolchain.

```sh
sh research/cyclotomic/numerators/check.sh
sh research/cyclotomic/numerators/check.sh --gp "$(command -v gp)" --moments
```

The first command uses the [archived signed inputs](signed.txt), regenerates the point prediction, checks the small lift, derivative targets, numerator transitions and 18 Lean results, and [ties the three calculations together](replay.txt). The two optional flags independently regenerate the signed inputs. PARI/GP 2.19.1 uses working precisions 68 and 73 and checks absolute precision before reduction. The [Python moment method](../independent/README.md#requesting-a-different-precision) computes the analytic row with moments through 63 modulo $3^{63}$ and logarithm series through 126. It takes several minutes. Both analytic runs agree with the point prediction, with
$$
 A^+\equiv58045881215353731976571537,\quad
 A^-\equiv18288487187668968162219123\pmod{3^{54}}.
$$
The 54-trit point prediction was available before the analytic runs finished. Each backend is independent of the other side's residues during generation. They share the signed and period conventions.

[numerators.py](numerators.py) checks the transition for $0\le t\le26$ and uses archived raw moments at $k=3,5,7$. The 54-trit comparison checks the corrected prediction for $0\le t\le25$ and the uncorrected 54 digits at $t=26$. The digit at precision 55 is an arithmetic prediction only. The norm, local square target and original divided values in [compare.py](compare.py) are consequences computed from the inputs. No script evaluates global Kato classes, certifies the external comparison theorems or proves the all-precision analytic congruence.
