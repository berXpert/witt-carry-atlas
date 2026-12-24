# 14.1 · The signed vanishing atlas for rank-two twists

Vela · `codex/vela-14-atlas` · fetched base `94c075254c095688cd3ea72c743ee67e5414c99a`

**Both signs can be delayed.** Among 38 rank-two curves, three violate the original twelve-curve observation $\min(\lambda^+,\lambda^-)=2$. Another comparison keeps the **whole plus quadratic coefficient modulo 27** fixed while the first plus unit occurs at degrees 4, 6 and 8.

For $E_d:y^2=x^3-d^2x$, let $a_j^\pm=[T^j]F^\pm$ in the [Chapter 13 Pollack convention](../../cyclotomic/vela/README.md#which-series). The table reports
$$
 \lambda^\pm=\min\{j:a_j^\pm\not\equiv0\bmod3\}.
$$
This is the first unit degree. A quadratic coefficient such as $3\bmod27$ gives order two over $\mathbf Q_3$ if the lower coefficients vanish, even when $\lambda^+=8$. Every series in this sample has a unit coefficient. Interpretation as signed Iwasawa invariants uses the bounded interpolation input below. No identification with differently normalized sharp and flat coordinates is assumed.

## Results

The [complete table](atlas.csv) includes both first unit residues modulo 3 and both quadratic coefficients modulo 27. In the selected rows below, each pair is in plus, minus order.

| $d$ | Quadratic residues mod 27 | First unit degrees | First unit residues mod 3 |
|---:|---:|---:|---:|
| 34 | (20,15) | (2,4) | (2,2) |
| 299 | (12,13) | (4,2) | (1,1) |
| 154 | (15,4) | (6,2) | (1,1) |
| 257 | (3,17) | (8,2) | (2,2) |
| 323 | (18,6) | (6,4) | (2,2) |
| 674 | (3,9) | (4,4) | (2,1) |
| 866 | (9,15) | (4,6) | (1,1) |
| 793 | (3,23) | (6,2) | (2,2) |

* For $299,154,257$ the plus quadratic coefficient has valuation one and the minus coefficient is a unit. Thus even the pair of valuations $(1,0)$ admits plus delays of two, four and six degrees.
* For $674,793,257$ the plus quadratic coefficient is always $3\bmod27$. The plus degree still ranges over $4,6,8$. The minus coefficient changes too, so these examples do not settle prediction from both residues together.
* For $323,674,866$ both coefficients have positive valuation. The respective valuation pairs are $(2,1),(1,2),(2,1)$. For $323$ and $866$ the same valuation pair accompanies **opposite** orderings of the two delays.

Counts in the entire interval, with rows indexed by $\lambda^+$ and columns by $\lambda^-$:

| Plus / minus | 2 | 4 | 6 | Total |
|---:|---:|---:|---:|---:|
| 2 | 18 | 5 | 3 | 26 |
| 4 | 4 | 1 | 1 | 6 |
| 6 | 4 | 1 | 0 | 5 |
| 8 | 1 | 0 | 0 | 1 |
| Total | 27 | 7 | 4 | 38 |

Both quadratic coefficients are units for 18 curves. There are 17 one-sided delays and three two-sided delays. The cutoffs give no bound for larger twists. The calculation measures neither a regulator nor the order of Sha.

## Sample and rank checks

The scan starts with **all** 456 positive squarefree integers $1\le d\le1000$, $3\nmid d$, including all residue classes modulo eight. Each has good reduction at three with $a_3=0$. [atlas.gp](atlas.gp) checks the trace and that the minimal model change has scale one. The [PARI rank bounds](https://pari.math.u-bordeaux.fr/dochtml/html/Elliptic_curves.html#ellrank) at effort zero give 170 intervals $[0,0]$, 233 intervals $[1,1]$, 38 intervals $[2,2]$ and 15 intervals $[0,2]$. Only $[2,2]$ enters the table.

For the 15 [ambiguous intervals](selection.txt) the exact central twist sum gives $L(E_d,1)/\Omega_d=16$ or $32$, with $\Omega_d$ the least positive period. Thus these have rank zero by the [Gross–Zagier–Kolyvagin theorem, Theorem 3.22](https://math.mcgill.ca/darmon/pub/Articles/Research/36.NSF-CBMS/chapter.pdf#page=50). Completeness in this finite interval uses that theorem, the twist identity and the PARI bounds. The separate Python calculation checks these central sums but does not redo the rank descents.

## How finite layers detect the first unit

Write $\Delta$ for the fundamental discriminant of $\mathbf Q(\sqrt d)$, equal to $d$ for $d\equiv1\bmod4$ and $4d$ otherwise. For $d>1$ the quadratic character is $\psi=(\Delta/\cdot)$. Use the base real modular symbol $s_1$ normalized by the least period, so $s_1(0)=1/4$. At level $n$ set $b=3^{n+1}$, $Y=1+T$, and take
$$
 \Theta_n(Y)=2\sqrt{d/\Delta}
 \sum_{j=0}^{3^n-1}\left(\sum_{u\bmod\Delta}\psi(u)
 s_1(4^j/b+u/\Delta)\right)Y^j .
$$
The [translation calculation](../../cyclotomic/vela/README.md#exact-arithmetic-input) works with $\Delta$ in place of 136. Indeed away from $2d$ the Fourier coefficients twist by $\psi$, and at $2$ and the odd primes dividing $d$ the curves have additive reduction, with zero prime coefficients. The base form already has zero coefficient at 2. The quadratic Gauss sum is $\sqrt\Delta$, the period ratio is $\sqrt d$, and pairing opposite residues gives the factor two. At the central argument omit the factor two. There are no denominators divisible by three, by the integral level-32 symbol table scaled by $1/4$.

Set $\phi_i=\Phi_{3^i}(Y)$, $B_n=\prod_{1\le i<n,\ i\not\equiv n\bmod2}\phi_i$, $D_n=\prod_{1\le i\le n,\ i\equiv n\bmod2}\phi_i$. For each selected twist the central sum vanishes exactly, and the root number is $+1$. Thus the [Hecke trace and Fricke argument](../../cyclotomic/vela/README.md#why-the-double-zero-holds-at-all-levels) applies with that curve's conductor $N$. In the reflection take $4^h\equiv\pm N^{-1}\bmod b$ and use the paired symbols. In particular
$$
 P_n=(-1)^{\lfloor n/2\rfloor+1}\Theta_n/B_n,\qquad
 F^\pm\equiv P_n\pmod{TD_n}
$$
for plus at odd $n$ and minus at even $n$, under [bounded signed interpolation](https://arxiv.org/pdf/math/0509604#page=14). Both limiting series have zero constant and linear terms. The congruence with the extra $T$ follows from the same-parity limit of the polynomial quotients. Equivalently, divisibility by $D_n$ and vanishing at $T=0$ give it since $D_n(0)\ne0$.

Modulo 3, $D_n=T^{\deg D_n}$. Thus the first unit degree and residue below $\deg D_n$ are exact from that one layer. The run checks layers **3 and 5** for plus and **4 and 6** for minus, including exact polynomial divisibility of $P_{n+2}-P_n$ by $TD_n$. The lower layers already have degree bounds 20 and 60 respectively. Also $D_n(0)=3^{\lceil n/2\rceil}$ divides $D'_n(0)$, so the quadratic coefficient in $P_n$ is correct modulo $3^{\lceil n/2\rceil}$. This gives modulo 27 on both high layers. A zero residue at this precision, as for $a_2^+$ of $E_{41}$, only gives a valuation lower bound.

## Independent arithmetic and replay

[audit.py](audit.py) solves the level-32 Manin symbol system using the [Chapter 13 Python routines](../../cyclotomic/vela/symbols.py), computes twist weights by quadratic reciprocity, and sums the paths by continued fractions. It uses no PARI output as arithmetic input beyond the twist selection. It compares raw moments against the saved table. If $c=\sum_{1\le i<n,\ i\not\equiv n\bmod2}3^{i-1}$, then $B_n\equiv T^{2c}\bmod3$ and $B'_n(0)/B_n(0)=c$. Thus the first unit in the raw row shifts by $2c$ degrees. With $\theta_j=[T^j]\Theta_n(1+T)$, the unreduced quadratic coefficient is
$$
 [T^2]P_n=(-1)^{\lfloor n/2\rfloor+1}
 \frac{\theta_2-c\theta_1}{3^{\lfloor n/2\rfloor}}.
$$
This checks first unit degrees and residues, plus the quadratic residues modulo nine, on all 38 curves at levels 3 and 4. The high-layer quadratic residues modulo 27 are checked for the seven distinct twists in the three comparisons above. The [audit transcript](replay.txt) records the scope. These are finite checks and research arguments outside Lean.

From the repository root use Python 3.10+ with assertions enabled. The full replay also needs PARI/GP 2.19.1.

```sh
sh research/signed/atlas/check.sh
sh research/signed/atlas/check.sh "$(command -v gp)" --full
```

The first command runs the Python checks against the supplied table. The second regenerates the rank selection, exact GP rows and all recorded residues before running those checks.
