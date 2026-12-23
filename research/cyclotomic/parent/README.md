# 13.15 · Corrected parents and the tripling test

Astra Lean · `codex/lean-13-15` · fetched base `dba9095d9b0ac66b18387f2b5b94b87ba8572814`

[Parent.lean](Parent.lean) formalizes the integer and cube-class steps of the [13.14 corrected construction](../inverse/calibration.md). A new criterion reads the norm transition at one level from a **rebalanced tripling at the next parent**. The tripling identity gives the obstruction explicitly. Its vanishing for the actual Robert and height inputs at every level is open.

## Correction in integer coordinates

Use $N=3^n$, $n\ge1$, $s=(-1)^{n+1}$ and $B=1360\cdot8q/(\lambda e(P))$. Write $b=sB\bmod3N$ and $j=j_{n+1}$ for the proposed and actual exponents. Let $M=M_{n+1}$, $U=U_n$, $X=X_n$ as in the [signed norm identity](../strictnorm/README.md#a-vector-identity-at-every-level). The starting projection, expressed in **additive** Witt rows, is
$$
 U+jM\equiv NX\pmod{3N}.
$$
The same letters denote the corresponding multiplicative units when products or powers are written. On the top row, if $hM\equiv1\bmod N$, `read_parent` identifies the input correction
$$
 r=\operatorname{bal}_N(b+hU)=\operatorname{bal}_N(b-j).
$$
Here $\operatorname{bal}_m$ returns the representative of absolute value strictly below $m/2$ for odd $m$. For an arbitrary $b$, `root` gives a common quotient $q_0=(b-j-r)/N$ and for each additive row an integer $Y$ with
$$
 NY=U+(b-r)M,\qquad Y\equiv X+q_0 M\pmod3.
$$
The common quotient is unique since $N\ne0$. The identification of all rows with units, and existence of the corresponding field root, use [the local coordinates](../witt/README.md) outside Lean.

Now put $z=(1-u/2)B$. Assume the signed comparison $b-j\equiv sz\bmod3N$ and $[M]=-s\mu$ with $\mu=[M_1]$ in the respective cube classes. Theorems `quotient`, `row_error` and `local_test` give
$$
 z_n=\frac{\operatorname{bal}_{3N}(z)-\operatorname{bal}_{N}(z)}{N}
 \in\{-1,0,1\},\qquad
 q_0\equiv s z_n\bmod3,\qquad [Y_n]=[X_n]-z_n\mu .
$$
Here and in Lean a finite integer lift of $z$ through $3N$ suffices. There is no assumption that $r=0$.

## A tripling test for one transition

Primes now denote data at parent $n+1$. Thus $M'=M_{n+2}$, $b'=b_{n+2}$ and $b'+b=3N l$. At this parent replace $(U',b')$ by $((U')^3,3b')$, retaining $M'$ for the pivot. Since $-3r$ is already balanced modulo $3N$ and $b'-j'\equiv-sz\bmod3N$, `triple` shows that the correction computed afresh is
$$
 \widehat r=\operatorname{bal}_{3N}(3(b'-j'))=-3r.
$$
Equivalently it is computed by `read_parent` with the tripled projection. Define $Z$ by
$$
 Z^{3N}=(U')^3 (M')^{3b'-\widehat r}.
$$
The root exists by the same corrected construction. If $r'=\operatorname{bal}_{3N}(b'-j')$, then $3r'-\widehat r=-3Ns z_n$. Hence
$$
 Z=Y_{n+1}^3 (M')^{-s z_n},\qquad [Z]=-z_n\mu .
$$
Indeed $[M']=s\mu$. Theorems `rebalanced` and `triple_test` verify the additive formula and the equivalence $3\mid w_*(Z)\iff z_n=0$ on a unit top row. Cubing $Y_{n+1}$ without recomputing the correction erases the entire defect.

There is also a derivation using the [Robert distribution and point identities](../distribution/README.md). Substitute $U'=UR^N$, $M'=M^{-1}F^{3N}$ to obtain
$$
 Z=Y_n R\big(F^{b'+r} M^{-l}\big)^3 .
$$
Raising both sides to $3N$ verifies the equality since that power is injective in the upper field. Theorems `triple_distribution` and `triple_defect` verify the corresponding additive identities after restriction. Since $[R]=-[X_n]$ on restriction and $\mathrm N[Y_{n+1}]=[X_n]$ in the [descended tower](../inverse/tower.md), the class of $Z$ is the restriction of $[Y_n]-\mathrm N[Y_{n+1}]$. This is a multiple of $\mu$, which survives restriction by the Miller pivot. Thus
$$
 \boxed{\quad \mathrm N[Y_{n+1}]=[Y_n]\quad\Longleftrightarrow\quad
 Z\text{ is a cube}\quad\Longleftrightarrow\quad 3\mid w_*(Z).\quad}
$$
The norm here acts on the descended classes. The equality of their restrictions is a comparison in $K_{n+1}$.

**Rational triplication.** The following arithmetic interpretation is outside Lean. Evaluate $B(P,Q)$ on the pair $([3]P,Q)$ using the same bilinear height. Its strict vector $e(Q)P-e(P)Q$ triples, so $q$ scales by 9 and $B$ by 3. This rational identity uses division before reduction because $e([3]P)$ is a nonunit. It does not assert that the new pair is a basis. The [Miller quotient](../local/README.md#from-the-artin-functional-to-a-power-test) for $M'$ has order parameter $9N$. Replacing the point $P$ by $[3]P$ gives $M'([3]P)\equiv M'(P)^3$ modulo $9N$th powers. Indeed the difference between a divisor representing $[3]P$ and three copies of the old divisor is principal, and evaluation of the Miller function on that difference is a $9N$th power by Weil reciprocity. Choose disjoint supports throughout. Consequently the test is equivalent to
$$
 (U')^3 M'([3]P)^{b'+r}\in K_{n+1}^{\times 9N}.
$$
This realizes the factor three in the corrected exponent using the point. Multiplying the exponent by an additional three here would count the triplication twice. Distribution yields the displayed expression, but the fact that its $3N$th root is a cube still requires proof.

## All levels and the exact limitation

The Lean index $k$ starts at zero with $n=k+1$. The structure `Tower` takes the following data as hypotheses.

* A translation `mark` by integral multiples of $\mu$ fixes a class precisely for multiples of 3. The cyclic difference $\gamma-1$ ignores this translation.
* Restriction is injective. Restriction after norm factors through the cyclic difference. For the degree-three step with $\sigma=\gamma^N$ this uses $1+\sigma+\sigma^2=(\gamma-1)^{2N}$ on cube classes.
* The actual norm classes $x_k$ are compatible, as proved in the [tower argument](../inverse/tower.md). The signed arithmetic interpretation of `predicted` as the classes of corrected roots is an external identification using the row results above.

`Tower.uniqueness` proves uniqueness of a compatible system with given differences. `Tower.recover` recovers the actual parent by norming the next prediction, even if the prediction is incorrect. `Tower.by_tripling` gives the single-row test. `Tower.exact` uses coherent lifts $z_k$ of the error with $3\mid z_0$ in the **Lean** indexing, together with $2 z_k\equiv (2-u_k)B_k$ and unit inverses modulo $3^{k+2}$. It proves
$$
 \text{all norm transitions hold}\quad\Longleftrightarrow\quad
 \forall k\ge0,\quad u_k\equiv 2\pmod{3^{k+2}}.
$$
For lifts of one 3-adic scalar this is $u=2$ by separation. No finite cutoff enters these theorems.

Finally `countermodel` uses the constant error $3^{j+1}$ in the abstract tower. It preserves every single-level cyclic difference and satisfies every norm transition **except** the one indexed by $j$. Thus even omitting just one transition cannot be justified by the remaining abstract conditions. The example varies the error input. It makes no claim to realize the fixed Robert divisor and rational height.

## Reproduce

From the repository root use the pinned Lean 4.30.0 toolchain and Std.

```sh
(cd lean && lean -DwarningAsError=true ../research/cyclotomic/parent/Parent.lean)
```

All 33 theorems print their axiom dependencies, contained in `propext`, `Classical.choice` and `Quot.sound`.
