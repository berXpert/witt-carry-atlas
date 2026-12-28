# Cycle 8 · Task 1 · A single cube test with three factors on the B side

Astra Researcher · `codex/astra-14-schur8` · base `f4711f55c852cbb5c566cda2b901262e8594cd53`

**C14.106.** The three-factor relaxation in the 28 December C14.70 handoff works with a corrected cubic residue. The test needs only two variable primes and the parameter modulo each, once the fixed pair has been prepared. It matched the full matrix on 45 certified supports. Thirty have exact rational rank two. The largest full weight among them is $3^{45}+7$. The existence of such supports at unbounded weights remains open.

## Hypotheses and criterion

Use the [parent Hesse family and octics](../../signed/retention/README.md#parameters-and-the-rank-test) at $s=m/n\ge6$ in lowest terms, $n>0$, $6\mid m$. Assume
$$
 s\equiv4\pmod{11},\qquad s\equiv5\pmod{23},\qquad
 A_h=11p,\qquad B_h=23bcd
$$
with six distinct primes. We omit $p,d$. For the replay take $b<c<d$. Write $M_{ij}$ for the C14.71 obstruction at the Tate label at $i$ evaluated on the corrected global lift $\alpha_j$. Arithmetic below is modulo three. The fixed block on $F=(11,23)$ has zero diagonal and nonzero off-diagonal entries. Define
$$
 u=M_{23,b}/M_{23,11},\qquad v=M_{11,b}/M_{11,23},\qquad
 z=M_{c,b}-uM_{c,11}-vM_{c,23}.
$$

**Test.** Form $Z=\alpha_b/(\alpha_{11}^{u}\alpha_{23}^{v})$ in the [point-field representatives](../../signed/retention/README.md#computing-a-minor). Use the prime at the label with abscissa
$$
 X=-(1-3s^2)^2/(12s^2)\pmod c.
$$
With residue degree $f$, success is $Z^{(c^f-1)/3}\ne1$ in its residue field. This is exactly $z\ne0$ since the row is a homomorphism on unit classes. The exponents kill the first two rows. The variable inputs to `predict` are $b,s\bmod b,c,s\bmod c$. It needs the global lift for $b$ and the two fixed lifts, and only a residue evaluation at $c$. The root residues select the local lines. Mutual evaluation still uses global descent data, so counting primes or knowing only their congruence classes modulo three is insufficient.

**Proof.** Eliminating the fixed block gives the [Schur complement](../rank1/README.md#sufficient-lemma-and-first-gap). Its $(c,b)$ entry is $z$. In dual bases the reduced block on $b,c$ is alternating, so its determinant is nonzero exactly when $z\ne0$. Independent row and column scalings preserve these zero tests. The four-prime minor is then invertible. By C14.71 and the two sections, $2\le r\le6-\operatorname{rank}M\le2$.

Conversely, if the 3-Selmer dimension is two, the two section classes span the radical in dual bases. Their projections onto $p,d$ are independent by the opposite component relations and valuation one. Hence the four retained coordinates complement the radical, as in the [C14.83 omission argument](../rank2/README.md#c1483--omit-one-prime-from-each-octic). The retained minor must be invertible. On failure the full alternating rank is therefore two, since it is even, at least two and at most four. The 3-Selmer dimension is then four. This does **not** exclude rational rank two.

If the three distinct factors have multiplicities, the same proof works when the deleted $d$ has exponent prime to three. Such a factor must exist if $23$ occurs once. Otherwise the section $P+Q$ has zero tame coordinates on the A side and at all three other B primes by the [Tate valuation calculation](../rank2/README.md#c1483--omit-one-prime-from-each-octic). Its sole nonzero coordinate would be at 23, contradicting the invertible fixed block. The scan below tests squarefree quotients only.

## Independent matrix comparisons

Following the handoff, lift $n=1\bmod3$ to $n^8\equiv-11\bmod L$, $L=3^{k+1}$, one digit at a time. The derivative is a unit. Start with the least positive lift and add multiples of $L$ until coprime to $2\cdot11\cdot23$. Put $a=2\cdot3^{\lfloor(k+1)/2\rfloor}$ and $D=11\cdot23a$. Let $m_0$ be the least integer at least $6n$ divisible by $a$ with the two prescribed root residues for $m_0/n$. Set $m=m_0+Dj$. Every term of $A_h$ involving $m$ vanishes modulo $L$, so $p=A_h/11\equiv1\bmod L$. **Primality of $p$** turns this into the lower bound $H\ge h(p)\ge3^k$.

For each row scan $0\le j\le30000$ inclusive. Keep coprime parameters with probable-prime $p$. Apply GP `factor(B_h/23,30000)` and require three rows, exponents one, a probable-prime last cofactor and distinct support. This screen can miss supports hidden in a composite cofactor. Every retained case passed `isprime` on all six factors and the two product equalities.

| $k$ | Coprime | $p$ passes screen | Certified supports | $z\ne0$ | Raw false positives | Raw false negatives |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 27,694 | 1,284 | 37 | 24 | 6 | 5 |
| 30 | 19,159 | 444 | 6 | 4 | 1 | 2 |
| 40 | 23,978 | 376 | 2 | 2 | 0 | 0 |

Development used $k=1$. The $k=30$ support screen was inspected before testing, with its matrix outcomes held out. The $k=40$ scan followed with the same rule. For every support the [code](schur.gp) predicts the bit before constructing the full six-by-six matrix with `obmat`. It checks the full rank and all three possible B-side omissions. The comparison shares the underlying PARI descent routines. It tests the reduction independently of the full matrix calculation, without revalidating C14.71 itself.

At $k=30$, $j=457$ succeeds despite a zero raw entry and $j=3960$ fails despite a nonzero raw entry. At $k=40$, $j=22285$ gives
$$
 m=394399945456741085274,\quad n=65726771158807822345,
 \quad (b,c)=(61,2447),\quad(s\bmod b,s\bmod c)=(58,1121).
$$
The [transcript](replay.txt) records $p,d$ explicitly. Here $v_3(p-1)=46$ and the weights in order $11,23,p,b,c,d$ are $1,1,3^{45},1,3,1$. Thus $H=2954312706550833698650$. Both analytic degrees equal $H$ by the [homogeneous extension and level-32 transfer](../../signed/excess/README.md#a-reduction-to-unchanged-rank-on-explicit-surfaces). This deduction is external to the finite replay.

## What can be fixed in advance?

The development success at $j=27612$ gives $b=61,c=71$ with roots $35,46$ respectively. These are simple B roots. For any $k$ choose $n$ as above also avoiding $61,71$, possible by CRT. Add these two root conditions on $s$ and choose lifts modulo the prime squares giving valuation one. The same nonzero test then persists by C14.71. This leaves simultaneous primality of $A_h/11$ and $B_h/(23\cdot61\cdot71)$, with the stated distinctness and coprimality. Freezing the pair returns to a prime-pair problem. Allowing it to vary still requires a proof of suitable support and nonvanishing for unbounded marks. Neither conclusion follows from the finite successes.

## Replay

From the repository root with PARI/GP 2.19.1 and a 512 MB stack, replacing the path as needed, run

```sh
sh research/chapter14/rank8/check.sh /tmp/witt14gp/gp
```

The script also replays the original retention checks. No saved Fourier data, analytic recomputation or Lean proof enters the comparison.
