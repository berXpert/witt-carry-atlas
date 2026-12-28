# Cycle 5 · Task 1 · The real signs in the cubic descent

Astra Researcher · `codex/astra-14-rank5` · base `9bbacc3f80a0f0da3b9930f557f477ace2288886`

**C14.94.** The two real places in [C14.90](../rank4/README.md) together add at most one to the ordinary 2-rank. That extra dimension occurs exactly when **every** element of $K^\times$ generating a square fractional ideal has equal signs at the two larger roots. A single unit with opposite signs suffices to eliminate it. Equal signs on all units alone leave a second test.

## The second test

Order the real roots of the 2-division cubic as $r_1<r_2<r_3$ and impose positivity at $r_2,r_3$. Write $C$ for the ordinary class group and $R$ for this ray class group. The map $R\to C$ is onto. Its kernel $D$ consists of sign pairs modulo the signatures of units, since principal ideals are trivial in $R$ exactly when they admit a generator positive at both places. Every sign pair occurs by using $-1$ and $\theta-c$ for a rational $c$ between the two larger roots. The unit $-1$ already kills simultaneous reversal, so $D$ is trivial or cyclic of order two.

For $[J]\in C[2]$, write $J^2=(v)$. The map $\delta:C[2]\to D$ records the sign pair of $v$. Changing the generator multiplies by a unit and changing the ideal representative multiplies by a square. In additive notation $\delta$ doubles a lift to $R$, so its image is precisely $D\cap 2R$. Therefore
$$
 d_2(R)=d_2(C)+\dim_{\mathbf F_2}(D/\delta C[2]),\qquad
 d_2(G)=\dim_{\mathbf F_2}(G/2G)=\dim_{\mathbf F_2}G[2].
$$
This proves the criterion. If unit signs agree, testing generators of $C[2]$ is enough. Counting a kernel of order two as an automatic rank increase would fail, for example, for the abstract quotient $C_4\to C_2$.

## Small Hesse controls

Use the same [sections and cubic](../rank4/README.md#two-models-and-independent-lower-bounds) first at $s=2$ as an auxiliary arithmetic control outside the marked family, then at $s=6$ on the parent line. No analytic conclusion at $s=2$ is needed.

* At $s=2$, GP certifies the cubic class and unit data with `bnfcertify`. Here $C=C_4$. Both fundamental units have matching signs at $r_2,r_3$, as does $-1$. For a generator ideal $J$ of $C$, the code checks $J^4=(v)$ and equal signs of $v$. This tests $[J^2]$, the generator of $C[2]$. Thus $d_2(R)=2$, confirmed separately by the ray group $C_4\times C_2$.
* At $s=6$, an integral element of norm $\pm1$ has opposite upper signs, hence $R\simeq C$. The script uses `bnfinit` to find a witness and verifies integrality, norm and signs directly. Full class-group certification was interrupted after about 63 seconds during exploration. No class-number estimate is used.

For both controls the two larger roots are precisely the positive roots. To check a candidate $g(\theta)$, [signs.gp](signs.gp) uses the signed remainder sequence starting with $f$ and $f'g\bmod f$. The drop of sign variations from zero to positive infinity equals the sum of the two signs. Indeed adjacent nonterminal entries have opposite neighbors at an internal zero by the negative remainder recursion, so only crossings of $f$ contribute. At a simple root $r$ the next entry is $f'(r)g(r)$, giving contribution $\mathrm{sign}(g(r))$. A zero sum certifies opposite signs.

## Local square classes and the large controls

The [replay](replay.txt) agrees at $s=2,6$ and the six-prime indices $12334,17306$. In order of dyadic roots $0,1,3\bmod4$, each entry below is the valuation parity and odd part modulo eight of $x-\theta$. GP requests 96 binary digits and checks that each difference retains at least three unit digits.

| Point | Real signs in increasing order | Root 0 | Root 1 | Root 3 |
|---|---|---|---|---|
| $P$ | $+,-,-$ | (0,7) | (0,7) | (0,1) |
| $Q$ | $+,+,+$ | (0,1) | (1,1) | (1,1) |

The script checks $f'(x_P)<0$ and $x_Q>0$, $f'(x_Q)>0$. Since $f(x)$ is a nonzero square, these locate $P$ between the first two roots and $Q$ above the last. The dyadic classes independently give the two ramification directions used in C14.90. They do not test the full unit group. In fact all real point classes have equal upper signs, so using only point abscissae cannot give a separating witness.

There is one further local restriction. A point class unramified at every finite place is either the identity or has $v_2(x)<0$, by the integral cases in C14.90. For negative valuation, $(x-\theta_+)(x-\theta_-)/x^2$ is $1\bmod8$ because $1/x$ is divisible by four and the two odd roots sum to an even number. Hence the square norm forces $x-\theta_0$ to be a square in $\mathbf Q_2$. Its character kills the class of the dyadic prime $\mathfrak p_0$ at the even root. One may thus replace $d_2(R)$ in the upper bound by $d_2(R/\langle[\mathfrak p_0]\rangle)$. A strict improvement needs evidence that this prime survives modulo doubles.

For the two large cubics, the local and real tests scale. Their ordinary 2-ranks, separating signatures, connecting maps and dyadic ideal classes remain uncertified. In particular C14.90 gives $r\le 3+d_2(C)$ even without the signature computation. The extra classes at 17306 and C14.70 remain unresolved.

## Replay

From the repository root with PARI/GP 2.19.1 and a 512 MB stack, replacing the executable path as needed, run

```sh
sh research/chapter14/rank5/check.sh /tmp/witt14gp/gp
```

The script also compares the [cycle 4 model transcript](../rank4/replay.txt). Both matched. It skips the optional rank attempts and any search for global units on the large controls. These are finite checks and research arguments outside Lean.
