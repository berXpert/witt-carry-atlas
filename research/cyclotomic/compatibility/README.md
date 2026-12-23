# 13.15 · Corrected norm transitions and the test at 243

Vela integration · `codex/vela-13-15` · fetched base `dba9095d9b0ac66b18387f2b5b94b87ba8572814`

**The independent local calculation gives $j_5=229\bmod243$ and normalized square $124\bmod243$.** The two other lifts, 67 and 148, fail. We have an exact criterion for every norm transition, and an evaluation using one fixed rational function on the two sides. **The proof of compatibility at all levels and hence of $u=2$ remains open.**

## Two recoveries before the height comparison

The [Robert calculation](local.txt) and the [odd quotient calculation](odd.txt) start each level from the curve and its orbit, with no proposed exponent, regulator or previous match as input. They share field arithmetic and the Miller quotient. The second uses the independent [degree-512 rational function](../robertnorm/README.md) $h=R/(R\circ[-1])$. The divisor identity gives $j_r=20 k_r\bmod3^r$ with $k_r$ the exponent for $h$.

| $3^r$ | Robert $j_r$ | Odd quotient $k_r$ | $(j_r/1360)^2$ | $(j_r+j_{r-1})/3^{r-1}\bmod3$ |
|---:|---:|---:|---:|---:|
| 3 | 1 | 2 | 1 | — |
| 9 | 5 | 7 | 7 | 2 |
| 27 | 13 | 2 | 16 | 2 |
| 81 | 14 | 25 | 43 | 1 |
| 243 | 229 | 218 | 124 | 0 |

The first row is the [direct base test](../robertnorm/torsion.txt). At the new lift the child unit lives in degree 472392. The two calculations give different blocks and use their respective normalizations.

| Input | Nonzero norm rows | Top digit measured in child | Candidates and their parent predictions |
|---|---:|---:|---|
| [Robert product](child.txt) | 14380 | 0 | $67\mapsto2,\ 148\mapsto1,\ 229\mapsto0$ |
| [Odd quotient](blocks.txt) | 13951 | 2 | $56\mapsto1,\ 137\mapsto0,\ 218\mapsto2$ |

For $r=n+1$, put $N=3^n$, $e=8N^2$. By [13.14](../inverse/calibration.md), the local matching exponent $j$ satisfies $U_n(M')^j\equiv X_n^N$ modulo $3N$th powers in the parent. Here $M'=M_{n+1}$ and $X_n$ represents the descended norm. The [same identity for $h$](../robertnorm/README.md#what-happens-to-the-corrected-classes) uses the undoubled weights. In each case [recover.py](recover.py) finds $j_0=j\bmod N$ one digit at a time by making $U_n(M')^{j_0}$ an $N$th power. It extracts its root $Y$, then checks all non-top rows against the norm recovered by [child.py](child.py). The last digit $a$ is unique because
$$
 j=j_0+Na,\qquad
 w_*(X_n)=w_*(Y)+a(-1)^{n+1}\pmod3
$$
on the top row at depth $3e/2-1$. The two exponent calculations are completed before comparison to the [strict rational prediction](../triplication/README.md). All 52488 coordinates at the new Robert lift agree, including implicit zeros. The new trit is determined by just the top row. This extends the direct local evidence by one digit. The [54-trit analytic comparison](../numerators/README.md) uses a separate method.

At $n=4$ the measurement uses the child modulo cubes through depth 708587, with coefficients modulo 9. The parent uses coefficients modulo 729 and working depth 314928, exceeding the power cutoff 288684. The [computation note](precision.md) proves that the norm only needs the first 115013 child coefficients modulo 3 here. Repeating with the original series through degree 708587 modulo 9 gives an identical transcript and complete vector.

## A single reduced denominator

Here is an all-level reformulation combining the three investigations. Fix $P=(-2,48)$ and $Q=(-16,120)$ on $E_{34}$. Let $m=3^r$, $r\ge1$, $x=e(P)$, $y=e(Q)$ with $e=\log_E/3$. Use [rational triplication](../triplication/README.md#one-numerator-for-the-height) to take residues $x_r,y_r\bmod m$, put $a=y_r/x_r\bmod m$ and $T=2(Q-aP)$. Write
$$
 h(T)=u_r/d_r\quad\text{in lowest terms},\qquad d_r>0 .
$$
Only this denominator is needed from the rational evaluation. Define
$$
 c_r=4\left((-1)^r17x_r/256\bmod m\right),\qquad
 v_r=d_r^{c_r}\bmod3m .
$$
Under the [height and projection comparisons](../strictnorm/README.md#a-vector-identity-at-every-level),
$$
 \boxed{u=2\quad\Longleftrightarrow\quad
           (-2)^{k_r}\equiv d_r^{c_r}\pmod{3^{r+1}}
           \text{ for unbounded }r.}
$$
The exponent $k_r$ on the left of the congruence is determined from the torsion evaluations of this same $h$. The symbol $u$ in the box is the BSD scalar, distinct from the integer $u_r$.

**Derivation.** Write $x(T)=X/d^2$ with reduced numerator $X$. The [coprimality argument for the divisor](../robertnorm/README.md#reading-the-strict-height-from-rational-values-of-h) applies to this $T$. Indeed $T$ is in $2E(\mathbf Q)$ and has smooth reduction at 2 and 17, so $X$ is a unit there. The monic numerator polynomial is $x^{256}$ modulo both primes. At good primes away from 68 the two zero divisors remain disjoint. Thus $d_r=\pm d^{512}R(-T)$, and $d_r$ is prime to 204. As $3m\mid d$ by strictness, monicity gives $d_r\equiv\pm X^{256}\bmod 3m$. The [strict numerator formula](../triplication/README.md#one-numerator-for-the-height) gives $4^B\equiv X^{2720x_r}$ for $B=1360\cdot8q/(\lambda x)$. Both $v_r$ and $(-2)^{(-1)^rB/20}$ are principal units with square $X^{(-1)^r136x_r}$ modulo $3m$. They agree, and $-2$ has order $m$ there. Thus the boxed test is exactly $20 k_r=(-1)^r B\bmod m$. Use the signed comparison and the fact that $B$ is a unit to conclude.

There is a corresponding Artin statement using the **one-sided** divisor. At primes dividing $d_r$ the point reduces into the pole orbit of $h$. With the [Gaussian character convention](../triplication/README.md#a-global-artin-formulation) the ideal $(d_r)^{c_r}$ acts on $E[3m]$ by the real scalar $v_r$. The fourth-power condition removes the twist. Its action equals $\gamma^{k_r}$ precisely when the congruence holds. This argument uses the rational denominator, so the zero orbit does not enter the ideal.

[exact.py](exact.py) computes both integers to check their gcd, using exact homogeneous differential addition, the adjacent points to fix the sign of $y(T)$, and divide-and-conquer evaluation of $R$. It does not factor the denominator. At $r=5$, $a=106$ and the reduced denominator has 41499134 bits. The [transcript](exact.txt) gives
$$
 d_5\equiv434,\qquad c_5=848,\qquad
 434^{848}\equiv328\equiv(-2)^{218}\pmod{729}.
$$
The [independent 68-fold calculation](../triplication/cm.txt) uses both orbits and the original smoothing. It gives $328^{20}\equiv394\equiv(-2)^{229}\bmod729$.

## What distribution and triplication establish

The [corrected parent classes](../inverse/calibration.md) satisfy
$\mathrm N[Y_{n+1}]-[Y_n]=z_n[M_1]$, where $z_n$ is the balanced trit at $3^n$ of $(1-u/2)B$. The [Lean calculation](../parent/README.md) shows how to recover this defect by tripling the child inputs and recomputing the balanced correction. If $b+b'=3N l$ for the alternating height predictions, with $r$ now denoting the parent correction, the resulting root satisfies
$$
 Z=Y_n R_{\rm carry}(F^{b'+r} M^{-l})^3 .
$$
Here $R_{\rm carry}$ is the [Robert distribution term](../distribution/README.md#the-top-digit-of-the-projected-unit), distinct from the monic rational function. The factor of three can be realized by $P\mapsto[3]P$ in the Miller quotient by Weil reciprocity. Consequently the transition is equivalent to $Z$ being a cube. Simply cubing the previously corrected root discards the defect.

For the Robert vectors at $n=2,3,4$, [recover.py](recover.py) also takes the three conjugates explicitly and tests the restricted norm against the preceding vector. A top-row perturbation upstairs is killed by this norm. Adding the lower pivot instead makes the test fail. These directly check the transitions down to $n=1,2,3$. Agreement of the measured and predicted classes at $n=4$ gives the next transition by the [recovery theorem](../inverse/calibration.md), without constructing $Y_5$.

**Missing proof.** The one-level difference equation and the tripling identity do not show $Z$ is a cube. The [formal countermodel](../parent/Parent.lean) allows a single missed transition while retaining all the others for abstract inputs. It does not change the result for the fixed divisor. An arithmetic proof still needs to identify the action of the denominator ideal with the torsion exponent for unbounded $r$, or to prove the equivalent cube test for all parents. The ordinary and split-prime results for [rank-two CM quotients](https://arxiv.org/abs/2611.09192) assume $p\equiv1\bmod4$ and do not supply this step at 3.

## Reproduce

Use Python 3.10+, `python-flint==0.9.0`, PARI/GP 2.19.1 and the pinned Lean toolchain. Set `FLINT_PYTHON` to the interpreter with python-flint if needed. Run from the repository root.

```sh
sh research/cyclotomic/compatibility/check.sh "$(command -v gp)"
sh research/cyclotomic/compatibility/check.sh "$(command -v gp)" --fields
```

The first command recomputes the rational data, checks 33 Lean results and compares saved local transcripts. The second also regenerates the local exponents and block vectors through 243 in parallel and checks the full parent prediction. Use `--full` in place of `--fields` to repeat the child calculation with the entire Robert series. The field arguments, ramification estimates, rational arithmetic and the conditional identifications of the BSD scalar are outside Lean.
