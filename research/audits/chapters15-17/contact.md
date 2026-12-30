# Chapter 15 contact review

Base `31c7e7a334b62f37f3a178d9857427b886ffa640`. For distinct ternary
words of length $n-1$ with $n\ge5$, **$\deg_t R\ge40$**. In particular
the bound 28 in [C15.5](../../CONJECTURES.md#chapter-15) cannot be attained.
This is a research argument with a finite calculation. Whether 40 occurs
remains open. No new Lean theorem is claimed.

Run the [checker](contact.py) from the root with Python 3.10+ and assertions enabled.

```sh
python3 -B research/audits/chapters15-17/contact.py
```

## Complete calculation at $n=7$

The checker uses the existing [ordinary ghosts](../../chapter15/review/check.py).
It reproduces the five minima at $n=6$ through degree 728 and computes all
729 words and 265,356 unordered pairs at $n=7$ through degree 2186 inclusive.
It compares the top 82 centered coefficients of every response at both
lengths against a separate calculation below. Odd centered powers vanish.
XOR of packed coefficient bytes detects disagreement at each degree.
The highest difference agrees with C15.1 and the first differences
at zero and one give $\deg_t R=\deg_t\Delta-2r_0-r_1$ by reflection.

| First difference $i$ | Pairs | Min $\deg_t R$ | $w$ | $v$ | $r_0$ | $r_1$ |
|---:|---:|---:|---|---|---:|---:|
| 1 | 177147 | 2024 | `112221` | `222221` | 47 | 54 |
| 2 | 59049 | 2020 | `102111` | `110122` | 30 | 88 |
| 3 | 19683 | 1986 | `001111` | `002122` | 14 | 138 |
| 4 | 6561 | 1926 | `111011` | `111222` | 41 | 92 |
| 5 | 2187 | 1752 | `000011` | `000021` | 4 | 180 |
| 6 | 729 | 1288 | `110111` | `110112` | 36 | 96 |

## Why the 36-coefficient test covers every $n\ge5$

Use the [centered ghost equation and stationarity proof](../../chapter15/review/residual.md)
with $z=(t-1)^2$, $u=1/z$, $m_j=(3^j-1)/2$, $b_j=m_i+j-i$ and
$E_j=u^{-b_j}(G_j(w)-G_j(v))$ for reversed rows $G_j$. Work modulo
$u^{36}$ in $E_j$. The following changes are needed when increasing
the width from 26.

1. For $i\le3$, slot four can affect the answer at displacement 26.
   Use all 81 four-digit prefixes, padded by zeros. Slot five first
   affects $E_j$ at displacement at least $(m_5-5)-(m_3-3)=106$.
   For $5\le j\le36$, the largest required index in $G_j$ is
   $m_3+36-3+35=81$. Compute these 82 coefficients from the integral
   centered equation. Only ages $r\le4$ enter since $m_5=121$.
   Replacing a row by its trits preserves its $3^r$-th power modulo
   $3^{r+1}$ by successive cubing. Modulus 243 therefore suffices for
   each power before multiplying by $3^{j-r}$ and dividing by $3^j$.
   Each packed cube has coefficients bounded by $82^2\cdot242^3<2^{40}$.
2. For $j>i$ with $i\ge4$ or $j\ge37$, use the same linear recurrence
   with ages 1, 2, 3. The direct displacement is at least $3^{j-1}-1$,
   age four starts at 36 and nonlinear terms start at least at 40 for
   $i\ge4$ or $j-1$ for $j\ge37$. The kernels use only the first three
   digits since $m_4=40$. For $4\le i\le36$ start with the difference
   triple $(1,0,0)$ at $i$, after scaling. Record only steps $j>i$.
   The 16-bit convolution lanes hold sums of at most $3\cdot36\cdot4$.
3. The stationary transition $S$ applies from step 37, so starting at
   $i=36$ also covers all later first differences. As $S^2(S+I)=0$
   modulo $u$, raising to 36 and multiplying by $(S+I)^{45}$ gives
   $S^{72}(S^{81}+I)=0$ modulo $u^{36}$ in characteristic three.
   Advance all 1,240 distinct triples at step 36 by 153 steps, checking
   opposite signs at steps 72 and 153. Including early rows gives
   130,540 distinct $E_j/E_j(0)$.
4. A normalized reading equals $(1-u)^{r_0}H(u)$ modulo $u^{36}$,
   with $H$ the normalized reversal of the residual in $z$.
   Since $(1-u)^{81}=1$ in this ring, multiplying each reading by
   $(1-u)^a$ for $0\le a<81$ includes the true inverse. The minimum
   degree over these 10,573,740 products after truncation is 20.
   Thus $\deg_t R=2\deg H\ge40$. A minimizing truncated product need
   not use the actual $r_0$ and can miss higher terms of $H$.
