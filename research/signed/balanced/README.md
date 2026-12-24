# 14.2–14.3 · The eight-entry test and precision transport in Lean

Astra Lean · `codex/lean-balanced` · fetched base `ac9c6a9a70d801f1b69ff1357145b1d71a28786f`

The [balanced-moment test](../reflection/README.md#four-differences-for-the-three-twists) now has a proof for arbitrary integer lifts of the level-three rows with the required symmetry and trace. A separate proof of the [13.24 precision target](../../cyclotomic/continuation/formal.md#first-theorem-to-implement) works at **every extraction degree** on integer coefficient sequences. Both files use only Lean's `Std`.

## Eight entries at conductor 81

In [Balanced.lean](Balanced.lean) the row has already been rotated to put the reflection center at exponent 13. With $Y=1+T$, column $r$ for $0\le r\le8$ has the following entries.

| Exponent | Entry |
|---|---|
| $r$ | $t(8-r)$ |
| $9+r$ | $3h(r)-t(r)-t(8-r)$ |
| $18+r$ | $t(r)$ |

Here $h$ is an arbitrary trace lift. This includes all reflected rows with each column sum divisible by three. Even asymmetric middle entries are allowed if the trace condition holds. For residues modulo three one can take any lifts of the top entries and choose the bottom entries by reflection.

Set $(a,b,c,d)=(t_5-t_3,t_7-t_1,t_8-t_0,t_2-t_6)$. The four tests in order are
$$
A=2(a+c+d),\quad B=2(b+c-d),\quad C=2(c-d),\quad D=2(c+d).
$$
`regroup` collects the shifted binomial sum by top entry. `matrix` checks the resulting $18\times9$ matrix modulo three by kernel reduction. `transform` extends this calculation to arbitrary $t,h$. The coefficients of $T^0$ through $T^9$ vanish modulo three, followed in degrees 10 through 17 by
$$
(A,-A,B,A+B,-A-C,-B,-B-D,C+D)\pmod3.
$$
In particular a test value need not equal the corresponding leading coefficient. At degrees 14 and 16 the surviving value has the opposite sign.

`criterion` locates the first nonzero coefficient in this range. `signed` transfers the result to a series $F$ under the explicit hypothesis
$$
[T^{k+6}]\Theta_{\rm rot}\equiv F_k+\sum_{i<k}w_{ki} F_i\pmod3,\quad 0\le k<12.
$$
The shift comes from $B_3\equiv T^6$, the level-three sign is positive, and multiplication by the rotation unit can mix in lower coefficients. This is why pointwise equality at all shifted indices would be too strong. The first surviving test gives signed degree $4,6,8,10$ respectively. If all vanish, `all_zero` shows that the differences all vanish modulo three. The conclusion is only $\lambda^+\ge12$.

Five example tables check every branch, including the [reported differences](../reflection/replay.txt) for $299,154,257$ and synthetic tables for 10 and the lower bound. The calculation of modular symbols, reflection, the Hecke trace and the signed interpolation relation remain external. The proof concerns the first two blocks at level three. It makes no claim about later blocks or a distribution across curves.

## What precision survives extraction?

[Transport.lean](Transport.lean) uses one representative $R$ modulo the entire product $D$, with $d=D_0\ne0$. For any $r\ge0$ define
$$
b_j=R_j-\sum_{i=1}^jD_i q_{j-i},\qquad q_j=b_j\mathbin{\mathrm{div}} d.
$$
Lean defines the recursion on every input by integer division. A successful extraction requires exact divisibility $d\mid b_j$ for every $j<r$. After a failure the later values have no extraction meaning. The output is $b_r\bmod d$.

* `extract_iff` identifies success with existence of a sequence $p$ for which $F=R-Dp$ vanishes below $r$. `unique` gives $p_j=q_j$ there. `value` gives $F_r=b_r-dp_r$ and `attain` realizes every integer in the output residue class.
* `weighted` propagates input moduli $d w_j$ to the carries if $d w_j\mid D_iw_{j-i}$ for $1\le i\le j\le r$. Division at step $j$ leaves modulus $w_j$ on the quotient. This handles failures as well as successful prefixes.
* Take $e>0$ and $W(k)=3^{\lfloor k/e\rfloor}$. `factor_bound` proves $D_0\mid D_k W(k)$ for a factor with constant 3 and all coefficients below $e$ divisible by three. `product_bound` closes this property under convolution using $W(x)W(y)\mid W(x+y)$. Thus one can take the smallest factor degree for the [cyclotomic products](../../cyclotomic/astra/README.md#precision-for-any-degree), given their reductions modulo three.
* `precision` uses $w_j=W(r-j)$. For $d=3^m$, agreement of each $R_j$ through $m+\lfloor(r-j)/e\rfloor$ trits suffices for identical success status and the same output modulo $3^m$.

For the product at levels 1 and 3 the last three examples verify the correction $R=9\Rightarrow b_2=249\equiv6\pmod9$ and the failure of $R=9+3T$ at index one. The latter also shows why the constant coefficient alone cannot certify compatibility.

These are theorems about integer lifts, with convolution defined directly by finite sums. The formalization does not construct a $\mathbf Z_3$ power series, derive cyclotomic reductions, combine separate remainders, prove optimal input trit counts, or establish the arithmetic hypotheses of any BSD comparison.

## Replay

From the repository root with the pinned Lean toolchain installed, run

```sh
sh research/signed/balanced/check.sh
```

This checks both files from source with warnings treated as errors. It needs no GP, generated symbol table, or Mathlib build.
