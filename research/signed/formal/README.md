# 14.3 · Finite certificates for signed degrees and the centered determinant

Astra Lean · `codex/lean-14-3` · fetched base `94c075254c095688cd3ea72c743ee67e5414c99a`

**Result on the supplied inputs.** For $D=299,154,257$ the three plus quadratic coefficients each have valuation one. The first unit degrees are $4,6,8$. For $D=323$ both signs are delayed beyond degree two. After making the regulator vector primitive, the determinant's first unit degree in $T$ equals the plus degree in all four examples. This last equality survives any two separate series multipliers with constant term one, including the two reflection corrections.

[Signed.lean](Signed.lean) checks the integer arithmetic and implications. It uses `Std` alone. The [symbol computation](slices.gp), the [coordinator's six-trit inputs](../determinant/README.md), interpolation, rank, integrality, the reflection law and the regulator conversion are external to Lean. No exact vanishing of the quadratic determinant or BSD formula is inferred from these residues.

## From finite layers to first unit degrees

Use the [Chapter 13 conventions](../../cyclotomic/vela/README.md), $Y=1+T$ and generator $4$. In the [replay](replay.txt), each row gives $D$, the index $h\bmod9$ with $4^hN\equiv\pm1\bmod27$ for conductor $N$, the first nine coefficients modulo three of the level-three plus quotient, the first five of the level-two minus quotient, and two triples of higher precision from levels five and four.

Write $F=Q_n+TD_n U$ with the signed quotient $Q_n$, integral $U$ and same-parity cyclotomic product $D_n$. This relation is a mathematical input. Since $D_n\equiv T^{\deg D_n}\bmod3$, agreement holds through degree $\deg D_n$, which is 20 at layer three and 6 at layer two. The supplied slices are inside those bounds. `first_of_slice` and `precise_slice` prove a first unit degree from matching residues through that degree, with no conditions on the remaining coefficients. `checked_cuts` and `degrees` apply this test to both signs. `both_delayed` records the failure of the proposed minimum of two in the fourth case.

Writing $(a,b,c)$ for degrees $(2,3,4)$, the final triples report $a^+\bmod27$ and all other entries modulo 9. The first four coefficients of $D_5,D_4$ are $(27,2457,170352,8660925)$ and $(9,270,6129,100746)$ respectively. PARI checks those coefficients. `layer5` and `layer4` prove the reported precision survives every integral correction $TD_n U$. In particular, the plus quadratic residues $12,15,3\bmod27$ force valuation one in each case (`equal_valuation`).

## Which cancellation is forced?

For a series $F=aT^2+bT^3+cT^4+\cdots$ with $F(T)=Y^H F(Y^{-1}-1)$, comparing cubics gives $b=(H-2)a-b$. Use $P=H_+=h+3/4$, $N'=H_-=h+1/4$, so $2(P-N')=1$. Write $R=(x,y)$ for the regulator, $\delta_j=y[T^j]F^+-x[T^j]F^-$. The coefficient relations imply
$$
4\delta_3=a^+y + 2(N'-2)\delta_2.
$$
`raw_cubic` and `cubic_tie` prove the congruence for any modulus. Hence a nonzero cubic can follow directly from a quadratic tie and the distinct reflection factors.

Center each sign by multiplying by $Y^{-H/2}$. Its cubic becomes $-a$ and the centered cubic determinant vanishes whenever the quadratic does (`center_cubic`). Put $W=T^2/Y=T^2-T^3+T^4+\cdots$. The coefficient of $W^2$ after centering is
$$
C=c-\frac{(H-2)(H-4)}8 a.
$$
Indeed the quartic in the centered $T$ series is $c-Hb/2+H(H+2)a/8$, and $aW$ already contributes $a$ to it. `quartic_formula` checks the reduction after clearing eight, a unit at 3. The quartic in the centered determinant as a $T$ series differs from $yC^+-xC^-$ by $\delta_2$.

| $D$ | $(\lambda^+,\lambda^-)$ | Raw $\delta_3$ | Raw $\delta_4$ | $yC^+-xC^-$ | Primitive determinant first unit degree in $T$ |
|---|---|---:|---:|---:|---:|
| 299 | (4,2) | 219 | 301 | 337 | 4 |
| 154 | (6,2) | 444 | 303 | 186 | 6 |
| 257 | (8,2) | 492 | 384 | 612 | 8 |
| 323 | (6,4) | 108 | 360 | 630 | 6 |

The middle three columns use the original regulator residues modulo $729$. `six_trits` checks these determinants, the quadratic tie, the exponent gap and both reflection conditions. `symbol_overlap` checks reductions against the low-precision triples and conductor indices. `quartic_valuations` gives valuations $0,1,2,2$ in the centered column.

**Primitive comparison.** In the first three examples $3\mid x$ and $3\nmid y$. In the last, divide the entire regulator by three first. Indeed $(234,69)/3=(78,23)\bmod243$ has the same unit pattern by `primitive_division`. Without that division the entire determinant for $E_{323}$ reduces to zero modulo three. With it, the determinant modulo three is just a nonzero multiple of the plus series. Theorems `change_first`, `first_det` and `centered_degree` prove the first-degree implication for arbitrary lower triangular changes with diagonal one applied separately on each branch. If expressed in $W$, the centered degrees are halved since $W$ has order two with leading coefficient one. That interpretation uses the series expansion in $W$ outside Lean.

## Reproduce

From the repository root with PARI/GP 2.19.1 and the pinned Lean 4.30.0 toolchain run

```sh
sh research/signed/formal/check.sh "$(command -v gp)"
```

This recomputes the four symbol rows, checks the saved output and compiles 24 standalone results with warnings treated as errors. Axiom reports use only subsets of `propext`, `Classical.choice` and `Quot.sound`. The coefficients in Lean are supplied explicitly. The GP replay shares the level-32 modular-symbol backend with the atlas. It does not generate the high-precision heights or derivatives.
