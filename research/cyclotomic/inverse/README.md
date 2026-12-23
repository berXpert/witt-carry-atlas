# 13.14 · The descended norm and the strict height on $E_{34}$

Vela integration · `codex/vela-13-14` · fetched base `e98306b34411354a2cc84910f47aca1ee18e3783`

**Result.** We evaluated the Hilbert 90 norm directly and by an independent inversion of the Witt transfer. Its cube class agrees in every row with the strict-height prediction at the three lifts through 81. We also obtain an all-level expression for the error in the prediction, a uniqueness theorem for the norm classes and a formula for their first nonzero row. **We have not proved $u=2$.** The error formula still needs a uniform vanishing argument.

| Parent $N=3^n$ | Child modulus | All rows compared | Nonzero | First depth | Norm top digit | Matching child exponent |
|---:|---:|---:|---:|---:|---:|---:|
| 3 | 9 | 72 | 9 | 49 | 0 | 5 |
| 9 | 27 | 648 | 130 | 307 | 2 | 13 |
| 27 | 81 | 5832 | 1467 | 2377 | 2 | 14 |

The [direct evaluation](../hilbert/README.md) uses the ordered Robert blocks, a tame cube root and an explicit nonzero Hilbert 90 sum. The [inverse calculation](inverse.py) uses the quotient of two blocks without constructing that sum. The [height prediction](../strictnorm/README.md) uses only the parent unit, point functions and rational arithmetic. The calculations share the curve, Robert series and field conventions. They test different operations on those inputs. The predicted exponent $229\bmod243$ has not been checked against the child unit.

## What is proved at every level

Let $X_n$ denote the norm, $W_n$ the balanced block at cyclotomic index zero, and $D_n=K_0\mathbf Q_3(\zeta_{3N}+\zeta_{3N}^{-1})$. The [small field argument](../hilbert/README.md#balanced-weights-and-the-small-field) places $X_n$ in this degree-$8N$ field. The [Lean development](../descent/README.md) proves the algebraic norm identities, including a cubic with exactly one nonzero root under the stated orbit and field hypotheses. Reversing the orbit inverts the norm class.

In additive notation for cube classes, $x_n=[X_n]$ is the **unique** system satisfying
$$
 (\gamma-1)x_n=[W_n],\qquad \mathrm N_{D_{n+1}/D_n}x_{n+1}=x_n.
$$
Our [tower proof](tower.md) gives $x_n$ explicitly after restriction as $(\gamma-1)^{2N-1}[W_{n+1}]$. From the first computed depth 49 it propagates the exact first depth $3N^2+7N+1$ in $K_n$. This is high enough to eliminate all lower-row contributions to the top transfer.

For the comparison put $e=8N^2$, $E=9e$, $d=E/2$ and use $w_*$ for the row at $3e/2-1$ in the parent. Use the [centered projection](../distribution/README.md) $U$ modulo $3N$, the child Miller unit $M'$ in $K_n$ and
$$
 b_{n+1}=(-1)^{n+1}1360\cdot\frac{8q}{\lambda e(P)}\pmod{3N}.
$$
Here $q=H(e(Q)P-e(P)Q,e(Q)P-e(P)Q)$ is the strict height, $e(S)=\log_E(S)/3$ and $\lambda=\log_3(4)/3$. The [rational recurrence](../strictnorm/README.md#six-trits-per-rational-triplication) computes the height ratio through $6t+7$ trits after $t$ triplications. The replay checks up to 61 trits on the arithmetic side.

**A scalar computed from the child alone.** Write $t$ now for the child uniformizer. In the child take any principal representative $B$ of $V_2/V_1$ and choose $a$ with $a^3\equiv B\bmod3$. Such a choice exists since the class descends and the parent parameter reduces to $t^9$. Set
$$
 G=\frac{B-a^3}{3a^3}\pmod{(3,t^d)},\qquad
 J_n=\sum_{r=0}^{2n+3}(-1)^r[t^{d-3^r}]G\pmod3.
$$
The [depth theorem](tower.md#only-the-last-row-feeds-the-last-row) and the high cube removals below give $J_n=w_*(X_n)\bmod3$ on a principal representative. Only $2n+4$ coefficients of $G$ enter. The cost of constructing the blocks remains.

Under the [height and reciprocity comparisons](../numerators/README.md#one-vector-in-all-three-calculations), the [signed norm identity](../strictnorm/README.md#a-vector-identity-at-every-level) therefore becomes
$$
 \boxed{\displaystyle
 \frac{w_*(U)+b_{n+1} w_*(M')-N J_n}{b_{n+1} w_*(M')}
       \equiv 1-u/2\pmod{3N}.}
$$
The denominator is a unit by the [Miller pivot](../witt/README.md#an-unconditional-pivot-for-the-point-function). The actual exponents alternate in sign under reduction. Their squares and the first trit give $j_{n+1}=(u/2)b_{n+1}$, so the identity requires no prior height match. Vanishing at unbounded $n$ would prove the equality by separation in $\mathbf Z_3$.

**Where the proof stops.** All non-top rows can be recovered from the parent by projection off the Miller line. Their agreement checks the computations without providing further digits of $u$. The top row is different. A single added Miller class is $\gamma$-invariant modulo cubes. It preserves the difference equation at one level, but its norm down one step is trivial. The uniqueness theorem therefore needs compatibility at the next level as well. Constructing the proposed classes by taking $N$th roots of $U(M')^{b_{n+1}}$ throughout the tower would already require every parent match. A noncircular route would derive the displayed numerator's vanishing from the fixed Robert divisor and the rational height, or construct compatible classes on the height side without presupposing these roots.

## Inverting the transfer

In the high unit range $3=t^E+O(t^{3E/2})$ and cross terms vanish. A coefficient at index $j$ of $G$ represents depth $E+j$. When $3\mid j$, removing its cube contributes the opposite coefficient at $E/3+j/3$ in $G$. This divides the distance to $d$ by three. Thus only the distances $3^r\le d$ feed the last row, giving the sum above. The reduced vector is independent of the initial cube removal by uniqueness of the [Witt factorization](../witt/README.md#coordinates-from-the-actual-local-field).

To recover every row, use the involution $\alpha:s\mapsto-s$ and project multiplicatively by $P(X)=(X/\alpha X)^2$. This is the identity on classes inverted by $\alpha$. It kills even generators and retains the odd part of a high vector. For odd $m<3e/2$, $3\nmid m$, the ordinary rows of $P(1+s^m)$ have coefficient 1 at $m$ and $-1$ at every $2^k m<3e/2$, $k\ge1$. Indeed modulo cubes this is $(1+s^m)(1-s^{2m})$ and $1-z=\prod_{k\ge0}(1+z^{2^k})^{-1}$. In particular even **ordinary** rows cannot simply be set to zero.

For an odd generator the [transfer polynomial](../witt/README.md#which-lower-rows-feed-the-next-pivot) before projection is
$$
 G_m(t)=\frac{m t^{9(m-1)}h(t)-t^{3m}-t^{6m}}{1+t^{9m}},
 \qquad h(t)=\frac{[-3]_{E_{34}}(t)-t^9}{3}\bmod3 .
$$
Here $[-3]_{E_{34}}(t)$ denotes the substitution on the uniformizer. Since $h(t)=-t+O(t^5)$, after high cube removal the first index and coefficient are
$$
 i(m)=\min(9m-8,E/3+m),\qquad
 c(m)=\begin{cases}-m&9m-8<E/3+m,\\1&9m-8>E/3+m.\end{cases}
$$
The first term comes from $h$ and the second from a single removal of $-t^{3m}$. Every other initial term is later than $9m-8$ or is the divisible term $-t^{6m}$, which moves beyond $E/3+m$. Removal only increases the index. The tie would require $m=3N^2+1$, even. The smaller index is odd, prime to three and strictly increasing with $m$. This proves triangular inversion. The code checks the pivots, subtracts the full reduced vectors and requires zero remainder.

## Reproduce

Use Python 3.10+, `python-flint==0.9.0`, PARI/GP 2.19.1 and the pinned Lean toolchain. Set `FLINT_PYTHON` if needed. From the repository root run

```sh
sh research/cyclotomic/inverse/check.sh "$(command -v gp)"
```

The [runner](check.sh) regenerates the direct, height and inverse calculations, compares the sparse vectors including implicit zeros, checks the [tower transitions](replay.txt) with an invariant perturbation, and compiles 33 Lean results. Only the abstract field and calibration statements in [Descent.lean](../descent/Descent.lean) are formalized here.

For a parent $3^n$, [inverse.py](inverse.py) takes child index $n+1$ in $2,3,4$. It verifies the scalar parametrization and computes the balanced block classes using the [13.13 substitutions](../pivot/README.md#direct-calculation-through-81). The inverse weights of the principal scalars are 1 modulo 3. The code keeps the last three blocks separate and uses $V_2 V_1^2$. Coefficients are taken modulo $3^{n+2}$ with series cutoff $(n+2)E$. The high calculation needs only two coefficient trits. [tower.py](tower.py) tests the cyclic difference and norm transitions in the respective parent fields. During development reducing a lower product by the upper polynomial before embedding gave false failures. Terms in the lower parameter are now truncated at its own cube cutoff before substitution.
