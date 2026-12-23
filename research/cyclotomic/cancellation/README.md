# 13.7 · Finite signed cancellation certificate

Astra Lean · `codex/lean-13-7` · fetched base `0327d326d7add22208b473fb2b0282d23d643a19`

[Determinant.lean](Determinant.lean) checks the integer calculation after the analytic coefficients and arithmetic regulators have separately been put in the same ordered pair of coordinates. It imports only `Std`. The existing Atlas Lean project and its audit are unchanged.

## E₃₄ at four trits

The [13.3 coefficient data](../trits.txt) give $A=(47,69)$ modulo $81$, in plus and minus order. The coordinator supplied the independent height calculation $R=(64,75)$ modulo $81$ in the matching convention. Both pairs, the period, the choice of generator $4$ and the arithmetic conversion are external inputs. No denominator clearing is needed on these **final** residues.

$$
\Delta=A^+R^- - A^-R^+=47\cdot75-69\cdot64=-891=-11\cdot81.
$$

For these integer representatives `e34_calculation` checks $\Delta\equiv0\pmod{81}$, $A\equiv 2R$ and $R\equiv41A$. The factor $2$ in the direction $A=cR$ is unique modulo 81 by `e34_scale` since $19\cdot64\equiv1\pmod{81}$. The observed scalar depends on the chosen normalization. The determinant test would still pass after multiplying the entire regulator pair by any unit.

## What the finite test establishes

- **Equivalence.** Write $A=(a,b)$, $R=(x,y)$ and take any modulus $m=3^n$. Given an inverse $va\equiv1\pmod m$, `det_iff` shows that $m\mid ay-bx$ exactly when $R\equiv(vx)A\pmod m$. `scalar_unique` proves uniqueness modulo $m$. The converse direction $A=cR$ uses $R$ as the first vector, with its own unit witness. Without a unit the implication can fail. For instance $(3,0)$ and $(0,27)$ have determinant zero modulo 81, yet the second pair is no scalar multiple of the first (`nonunit_control`).
- **Lifts.** `lift` and `e34_lifts` allow arbitrary changes to all four representatives by multiples of 81. Since $3$ divides both minus entries, `one_less_plus` and `e34_weighted` even allow both plus entries to vary by multiples of 27. This reduced precision is for the determinant alone. The quotient $A^+/R^+$ uses all four trits for the four-trit scalar.
- **Scaling.** `clear_factor` proves that including a common multiplier $3^k$ on the second vector requires a test at modulus $3^{n+k}$ for the original modulus $3^n$. `change_basis` proves that applying the same matrix to both vectors multiplies the determinant by the determinant of the matrix. The specific matrix $\left(\begin{smallmatrix}2&6\\2&-2\end{smallmatrix}\right)$ has determinant $-16$ with inverse $5$ modulo 81 (`signed_basis`). This only checks preservation under simultaneous transformation. It cannot verify a conversion applied to one side alone or certify the upstream $\log_3(4)^2$ division.

## Controls and interpretation

`e34_boundary` reduces the precision by one more trit on each coordinate separately. Each change can turn the zero into a nonzero residue. `e34_controls` shows that changing $R^-$ to $-R^-$ passes modulo 3 and fails modulo 9, while exchanging the two regulator entries fails already modulo 3.

The nonzero integer $-891$ has valuation four. The underlying 3-adic determinant is only known from these inputs to have valuation **at least** four. Indeed, changing $75$ to $156$ preserves the data modulo 81 and gives determinant $2916$, divisible by 243. The original integer determinant fails this stronger divisibility test (`e34_fifth_trit`).

The finite arithmetic is kernel-checked. The identification of the residues with elliptic-curve quantities, all higher trits, an exact cancellation identity and either BSD leading-coefficient formula remain outside the certificate.

## Separate conditional test at ten trits

The coordinator supplied another pair of inputs from PARI/GP overconvergent derivatives and heights. At $3^{10}=59049$ these are $A=(6608,44538)$ and $R=(3304,22269)$. This extra precision comes from a different calculation. The 13.3 exact symbol check still stops at $3^4$.

`gp10_inputs` verifies reduction to the four earlier residues, determinant zero modulo 59049 and $A\equiv 2R$. `gp10_scale` verifies uniqueness of that scalar using $53884\cdot3304\equiv1\pmod{59049}$. `gp10_weighted` checks all lifts with nine trits on the plus entries and ten on the minus entries for the determinant alone. These particular integers happen to yield determinant exactly zero. Adding 59049 to the minus regulator preserves all ten input trits and produces a determinant nonzero modulo $3^{11}$ (`gp10_boundary`). The 3-adic comparison is conditional on the supplied precision and matching normalization.

## Reproduction

From the repository root, use the existing pin.

```sh
(cd lean && lean --version && lean -DwarningAsError=true ../research/cyclotomic/cancellation/Determinant.lean)
```

The replay used Lean 4.30.0, commit `d024af099ca4bf2c86f649261ebf59565dc8c622`. All 21 `#print axioms` reports used at most `propext`, `Classical.choice` and `Quot.sound`. The four closed controls `e34_boundary`, `e34_fifth_trit`, `e34_controls` and `gp10_boundary` used no axioms.
