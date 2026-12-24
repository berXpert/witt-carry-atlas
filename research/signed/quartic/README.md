# 14.3 · Centered quartics across the 38 rank-two twists

Vela · `codex/vela-quartic` · fetched base `ac9c6a9a70d801f1b69ff1357145b1d71a28786f`

**The extrapolation from 299, 154 and 257 fails on three twists.** On 386 and 731 the signed first unit degrees agree, as do the valuations of *all four* entries of the centered quartic and regulator. Yet the arithmetic determinant has valuation 3 on 386 and 2 on 731. The analytic comparison separates them already modulo 27. In the other direction, 371 has an extra trit of cancellation even with a single trit of delay in its quadratic coefficient.

## Test and scope

Use all 38 rows of the [14.1 atlas](../atlas/README.md), with the same generator 4 and Pollack sign order. Following [14.3](../determinant/README.md), write $A=[T^2]F$, $J=[T^4]F$, $W=T^2/(1+T)$ and $H_\pm=h+(3/4,1/4)_\pm$, where $4^h=\pm N^{-1}$ in $1+3\mathbf Z_3$. Here $C$ denotes just the quartic vector
$$
 C_i=[W^2]\big((1+T)^{-H_i/2}F^i\big)
     =J_i-(H_i-2)(H_i-4)A_i/8 .
$$
Let $D=[C,R]$, $Q=[C,A]$ with $[x,y]=x^+y^- -x^-y^+$. The signed regulator $R$ is computed from rational points. The analytic determinant $Q$ uses no points. On each row the numerical checks give
$$
 A\equiv kR,\qquad Q\equiv kD\pmod{729},\qquad
 k=2\prod_v c_v/\#E(\mathbf Q)_{\rm tors}^2\in\mathbf Z_3^\times .
$$
Consequently the two quartic valuations agree at the available precision. These checks leave the exact scalar, global saturation and $\Sha$ open.

Write $s=\min_i v_3(R^i)$, $R_*=R/3^s$ and $D_*=[C,R_*]$. There is a unique unit entry of $R_*$ on 20 rows. Call it the pivot and let $i$ be the **other** sign. The prediction tested was
$$
 v_3(D_*)\stackrel{?}{=}(\lambda^i-4)/2.
$$
The sign is chosen from the regulator before inspecting the quartic. It need not have the larger $\lambda$ when both signs are delayed.

| Condition | Twists | Observed $v_3(D_*)$ with counts | Matches |
|---|---:|---|---:|
| $\lambda^+=4,\lambda^-=2$ | 4 | 0 (4) | 4 |
| $\lambda^+=6,\lambda^-=2$ | 4 | 1 (2), 2 (1), 3 (1) | 2 |
| $\lambda^+=8,\lambda^-=2$ | 1 | 2 (1) | 1 |
| $\lambda^+=2,\lambda^-=4$ | 5 | 0 (5) | 5 |
| $\lambda^+=2,\lambda^-=6$ | 3 | 1 (2), 2 (1) | 2 |
| Both delayed, $s=1$ | 3 | 0 (2), 1 (1) | 3 |
| Both units, $\lambda^+=\lambda^-=2$ | 18 | 0 (10), 1 (5), 2 (1), 3 (1), 4 (1) | outside test |

Thus 17 of 20 match. The original narrower plus test with $(v_3(R^+),v_3(R^-))=(1,0)$ survives on 154, 257, 299, 721 and 793. Only 257 tests degree eight. In the both-delayed group the respective unscaled valuations for 323, 674 and 866 are $2,1,1$. Dividing the regulator by three leaves $1,0,0$ with five trits of precision. On the both-unit rows $v_3(D_*)$ measures the agreement of $C^+/R^+$ with $C^-/R^-$, reaching four on 265. See [all valuations and residues](valuations.csv).

## What the degree forces

With a unique pivot the nonpivot term involving $R_*^i$ disappears modulo 3. Thus $D_*$ reduces to a unit times $C_i$. Since $3\mid A_i$, reflection and centering give $C_i\equiv J_i\bmod 3$. This proves the zero-valuation test exactly for $\lambda^i=4$ and a lower bound of one for $\lambda^i\ge6$ under the signed series hypotheses. Higher digits depend on both products.

Put $x=C^+R_*^-$, $y=C^-R_*^+$ and $t=\min(v_3(x),v_3(y))$. If the valuations differ, $v_3(D_*)=t$. For equal valuations the extra trits count how long $x/3^t$ and $y/3^t$ agree. The three misses all predicted one.

| $d$ | $(\lambda^+,\lambda^-)$ | $R$ | $C$ | $t$ | $(x/3^t,y/3^t)\bmod 9$ | $D\bmod729$ | $Q\bmod729$ |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 371 | (2,6) | (203,372) | (484,312) | 1 | (4,7) | 72 | 288 |
| 386 | (6,2) | (72,448) | (225,650) | 2 | (4,7) | 54 | 108 |
| 731 | (6,2) | (207,355) | (63,139) | 2 | (1,2) | 153 | 612 |

For 386 and 731 the first extra factor already occurs in both products. Only 386 gains a further factor upon subtraction. The [unit comparison](../units/README.md) and [conductor criterion](../criterion/README.md) now distinguish the two mechanisms.

## Two computational routes

1. [sweep.gp](sweep.gp) computes $E_d:y^2=x^3-d^2x$ at working precisions 16 and 19 in PARI/GP 2.19.1. It takes `ellrank` point candidates and calls `ellsaturation` with bound 7. The [height conversion](../../cyclotomic/regulators/README.md#independent-normalization) applies $\left(\begin{smallmatrix}2&6\\2&-2\end{smallmatrix}\right)$ to `ellpadicregulator` and divides by $\log_3(4)^2$. The twisted overconvergent symbol uses the [original splitting](../determinant/README.md#computation-and-limits). After checking the lower two terms through nine trits it imposes the double zero, so only normalized logarithm products through degree two are needed. The cubic reflection identity, leading line, scalar and output agreement are checked through six trits. [Replay rows](replay.txt) give $[d,k,H,A,R,J,C,D,Q,[T^3][F,R]]$ followed by the point pair. All residues are modulo 729. [readout.py](readout.py) checks the points, determinants, centering, atlas quadratics modulo 27, valuation cases and overlap with all eight original rows.
2. [finite.py](finite.py) uses the independent Python Manin solver with the [atlas twist weights](../atlas/audit.py). For levels 5 and 4 respectively it divides the signed numerator by the opposite-parity factors, obtaining $P$. For the remaining modulus $L$ it subtracts $T L\, [T]P/L(0)$ and verifies divisibility of the first three coefficients of $L$ by 9. Under [bounded interpolation](../../cyclotomic/vela/README.md#which-series) and the double zero, the residual ambiguity is $T^2L$ times an integral series. Thus both $A$ and $J$ are fixed modulo 9. An independent search for $h\bmod 9$ gives $C$, and all 38 analytic quartic determinants agree modulo 9.

For the three misses, take the nonpivot sign one layer of the same parity deeper, level 6 on 371 and 7 on 386 and 731. This gives $A_i,J_i\bmod27$. The shift modulo 9 suffices since $3\mid A_i$. Both $A_i,C_i$ are multiples of three, so the pivot values modulo 9 suffice in each product. The exact finite results are
$$
 (Q_{371},Q_{386},Q_{731})\equiv (18,0,18)\pmod{27}.
$$
This gives analytic valuations $2,\ge3,2$ independently of the height computation. A [deeper exact calculation](../contact/README.md#exact-finite-quartics) gives 27 modulo 81 on 386, confirming valuation three. The finite test alone makes no assertion about $R$.

## Reproduce from the repository root

```sh
sh research/signed/quartic/check.sh
python3 -B research/signed/quartic/finite.py
sh research/signed/quartic/check.sh /path/to/gp --full
```

The first command audits the stored results. The full check includes the exact Python test and compares a fresh PARI transcript byte for byte, including the chosen point representatives.
