# 13.24 · Exact precision for ternary power series

Astra Lean · `codex/lean-13-24` · fetched base `59d3c753c511d68fc396ecbdccfc2db5255bc7fb`

**At degree $r$ the least uniform input precision is $m+\lfloor r/e\rfloor$ trits.** This remains necessary if both representatives are known to admit lifts vanishing below $r$. Testing existence alone saves one trit precisely at the positive multiples of $e$.

[Sharp.lean](Sharp.lean) works in $\mathbf Z_3[[X]]$ with the [13.23 extraction and ternary factors](../universalformal/README.md). Given a nonempty list of distinct natural numbers $k$ in any order, let
$$
 B_k=1+(1+X)^{3^k}+(1+X)^{2\cdot3^k},\qquad
 D=\prod_k B_k,\qquad m=\#\{k\},\qquad e=\min_k 2\cdot3^k .
$$
Thus `layer k` is the shifted cyclotomic polynomial at level $k+1$ and $D(0)=3^m$. The earlier [research proof](../astra/README.md#precision-for-any-degree) numbers levels starting at one.

For an integral representative $R$ modulo $D$, `success D R r` means that the lower $r$ exact divisions succeed. Equivalently, some integral $U$ gives $X^r\mid R+DU$. When successful, `carry D R r` is the residue of the degree-$r$ coefficient of any such lift, taken modulo $3^m$.

| Lean result | Guarantee |
|---|---|
| `weighted` | Inputs agreeing at coefficient $i$ to $m+\lfloor(r-i)/e\rfloor$ trits through $i=r$ have equivalent success and, on success, congruent outputs. |
| `sharp_iff` | Among successful inputs, agreement to $n$ trits through degree $r$ always determines the output if and only if $n\ge m+\lfloor r/e\rfloor$. |
| `sharp` | One monomial supported below $e$ realizes the failure with one fewer trit, including the exact surviving digit. |
| `prefix_iff` and `empty_prefix` | For $r>0$ the least uniform precision to decide success alone is $m+\lfloor(r-1)/e\rfloor$. At $r=0$ success is automatic. |

For instance, levels 1 and 3 give $e=2$, $m=2$. At degree two, two trits decide success, but the compatible inputs $0$ and $9$ already differ in their outputs by $-3\bmod9$. At degree three the same obstruction moves to $9X$. Thus the worst case need not involve the constant coefficient. The weighted budget is sufficient, with no claim that each of its entries separately is minimal.

## Integral argument

The Lean proof uses exact division by $D(0)$ on successful prefixes. It avoids expanding a reciprocal over a fraction field.

1. `Cost e m D` means $3^m\mid D_i 3^{\lfloor i/e\rfloor}$ for every $i$. Each factor has cost one by its reduction $X^{2\cdot3^k}$ modulo three. The floor inequality and antidiagonal multiplication give `cost_product`.
2. Let $E$ be the difference of the inputs. Under the weighted hypothesis, `prefix_budget` successively constructs the quotient prefix $Q$ through degree $r$, with $3^{\lfloor(r-i)/e\rfloor}\mid Q_i$. In fact `budget_mul` shows that $DQ$ always satisfies the original budget, so the next coefficient of $E-DQ$ has enough factors of three to continue. The result is $E+DU\equiv0\bmod X^{r+1}$. Adding or subtracting this lift transports compatible representatives without changing the output class.
3. Write $r=j+he$ with $0\le j<e$. Remove the unique smallest factor and write $D=(3P+X^e)F$ with $P(0)=1$ and $F(0)=3^{m-1}$. The difference of powers identity in `leading_witness` gives
   $$
   3^h X^j P^h F\equiv(-1)^h X^r F\pmod D .
   $$
   The right side already has the required zeros. Its degree-$r$ coefficient is $(-1)^h3^{m-1}$.
4. Since the other factors all have degree at least $e+1$, $P^h F$ has cost $m-1$ with denominator $e+1$. At a displacement $0<i\le he$, `gap` gives
   $$
   \left\lfloor i/(e+1)\right\rfloor +1+\left\lfloor(he-i)/e\right\rfloor\le h .
   $$
   Hence every term after the initial monomial on the left fits the weighted budget. By `discard_tail` that monomial $W=3^{m+h-1}X^j$ alone succeeds and has the same output. The nonunit property of three proves that the residue differs from zero. Comparing $W$ with zero proves `sharp_iff`. The first failure on $W$ is at the division at degree $r$ itself, giving the lower bound for testing a prefix of length $r+1$.

The upper bound allows repeated levels if the product itself is given. The lower bound uses distinctness to isolate the smallest factor. Separate residues at individual factors are not assumed to define an integral product representative. Constructing those representatives from signed rows, passage to a limiting series and arithmetic interpolation remain separate tasks.

## Reproduce

Prepare the [pinned Lean 4.30.0 and Mathlib dependencies](../universalformal/README.md#reproduce) once, then run from the repository root

~~~sh
sh research/cyclotomic/sharpformal/check.sh
~~~

Set `LEAN_PROJECT` to the absolute path of a populated `lean` directory to reuse matching dependencies. The script verifies all three project pins and rebuilds `Universal.lean` and `Sharp.lean` in a fresh temporary directory, with warnings treated as errors. It checks the 17 predecessor reports and [19 new axiom reports](axioms.txt). Only `propext`, `Classical.choice` and `Quot.sound` occur. The certificate is standalone and separate from the Atlas library audit.
