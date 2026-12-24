# 13.23 · Universal carry laws in Lean

Astra Lean · `codex/lean-13-23` · fetched base `8bc0bc51c0b0faeafdf96f6c5669141868a5282b`

[Universal.lean](Universal.lean) proves the extraction and change-of-variable laws for Mathlib power series. The coefficient ring can be any integral domain. The theorem `padic_extract` applies them to $\mathbf Z_3[[T]]$ with actual shifted ternary factors. This extends the [integer sequence results](../../signed/balanced/README.md) and implements part of the [13.24 plan](../continuation/formal.md).

## Extraction

Write $D_0=d\ne0$. Given one representative $R$ modulo the **product** $D$, set $Q_0=0$. At a successful step compute

$$
 b_j=[T^j](R-DQ_j),\qquad Q_{j+1}=Q_j+(b_j/d)T^j .
$$

The test for degree $r$ requires $d\mid b_j$ for every $j<r$ and returns $b_r$ without a final division. `exactDiv` uses choice in the ring and supplies zero on failure. Disregard all terms after the first failure. No division algorithm in $\mathbf Z_3$ is assumed.

* `extract_iff` proves that success is equivalent to the existence of $F=R+DU$ with zeros below $r$. The prefix $Q_r$ gives one such $U=-Q_r$.
* `lift_value` shows that **every** such $U$ agrees with $-Q_r$ below $r$ and $F_r=b_r+dU_r$. The proof cancels $D$ on vanishing prefixes by induction, using the antidiagonal convolution formula at the first possible nonzero degree.
* `attainable` gives the converse for each value. The possible $F_r$ are exactly $b_r+dA$ in the coefficient ring $A$. In particular over $\mathbf Z_3$ with $d=3^m$, taking $U=-Q_r$ and $U=T^r-Q_r$ gives different next trits with the same input. A zero residue cannot certify a higher zero.
* `shift_iff` and `shift` show that $R\mapsto R+DS$ preserves success and changes $b_r$ by exactly $dS_r$.

For rank zero take $r=0$ with no initial test. Rank one requires the constant zero. Rank two requires both the constant and linear zeros. The arithmetic assertion of those zeros for a particular series is external.

## Another layer

Lean uses $k=n-1$ for the factor at conductor $3^n$. Set $q=3^k$, $e=2q$ and $B=1+(1+T)^q+(1+T)^{2q}$. Theorems `frobenius` and `layer_shape` prove $B=T^e+3P$ integrally by repeated cubing. A list of $m$ factors has constant $3^m$ by `constant_modulus`.

Suppose the new representative $R'=R+DS$ succeeds for $DB$ at degree $r$. Let $Q'$ be its quotient prefix through degree $r-1$. Then `refine_product` gives success at the old level and the exact identity

$$
 b'_r=b_r+d\bigl(S_r-[T^r](BQ')\bigr).
$$

`next_trit` gives $b'_r\equiv b_r+d(S_r-Q'_{r-e})\pmod{3d}$, where the subscript denotes a coefficient and negative indices give zero. The correction **includes equality** $r=e$. Dropping it fails already for $R=0$, $R'=DB$, $S=B$, $Q'=1$ at $r=e$, as in the [boundary example](../astra/README.md#one-more-layer). The new representative is a required input.

## Generator and signed coordinates

`leading` proves that substituting $TV(T)$ preserves the lower zeros and scales $F_r$ by $V(0)^r$. `coordinate_carry` transports the extracted residue under simultaneous substitution in $R$ and $D$. For generator inversion `inverse_generator` proves $(1+T)(1+TV)=1$ with $V(0)=-1$. `reverse_layer` proves divisibility of the transformed factor by the original via $a=(1+T)^q$, $b=(1+TV)^q$, $ab=1$ and $1+b+b^2=(1+a+a^2)b^2$. Consequently `inverse_fixed` keeps the **original** product modulus. The residue scales by $(-1)^r$ even when it is divisible by three.

Take signed pairs in plus, minus order and $\Delta(a,x)=a^+x^--a^-x^+$. The following tests allow either local sign convention provided the input pairs use the same coordinates.

| Theorem | Content |
|---|---|
| `signed_pair` | With two vanishing lifts, the determinant test on the true coefficients is equivalent to the one on the two carries at every common precision $m\mid d_+,d_-$. |
| `basis_iff` | Applying the same two-by-two matrix with unit determinant to both pairs preserves the test. |
| `common_power` | For $d\ne0$, $dm\mid\Delta(a,dx)$ iff $m\mid\Delta(a,x)$. Removing a common $3^h$ from the regulator costs $h$ trits in this determinant comparison. |
| `primitive` | Given $u\cdot x=1$, $a\equiv sx\bmod m$ iff $m\mid\Delta(a,x)$ and $s\equiv u\cdot a\bmod m$. Either unit coordinate supplies such a $u$. |
| `determinant_step` | With $m\ne0$, $3\mid m$ and $\Delta(a,x)=mc$, the next test on $a+mi,x+mj$ passes iff $3\mid c+\Delta(i,x)+\Delta(a,j)$. The theorem allows any divisor of $m$ in place of three. |

These identities use no interpolation theorem, height computation, basis certification or proportionality assumption. The [integer recurrence](../transport/README.md) and the arithmetic comparisons require their own inputs. The new certificate leaves the construction of compatible representatives from separate layers and the general sharpness of the input precision bound open.

## Reproduce

From the repository root with the pinned Lean 4.30.0 toolchain, populate missing dependencies once and run

~~~sh
(cd lean && lake exe cache get Mathlib.RingTheory.PowerSeries.Substitution \
  Mathlib.RingTheory.PowerSeries.Inverse Mathlib.NumberTheory.Padics.PadicIntegers \
  Mathlib.Tactic.Ring)
sh research/cyclotomic/universalformal/check.sh
~~~

`LEAN_PROJECT` may specify an absolute path to another populated `lean` directory with identical pins and Lake configuration. The script checks those files, treats warnings as errors and diffs the [17 axiom reports](axioms.txt). Only `propext`, `Classical.choice` and `Quot.sound` occur. The certificate is standalone and outside the Atlas library audit.
