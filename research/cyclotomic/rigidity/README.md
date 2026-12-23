# 13.9 · What would determine the common unit?

Astra Lean · `codex/lean-13-9` · base `090bb26da61645a82955aaa117df5be81a965ad0`

[Chapter 13](../README.md) · [Arithmetic prefactor](../scalar/README.md) · [24-trit comparison](../precision/README.md) · [Lean certificate](Unit.lean)

**A sufficient condition for exact equality.** At each precision find an odd rational square representing half the common scalar. If the adjacent numerators and denominators satisfy the cross-product bounds below, the only possible scalar is 2. This route does not require a Sha formula or even a fixed rational candidate. Establishing the bounds for the actual $E_{34}$ digits is open.

**A limitation.** Removing any finite list of primes from the permissible divisors of a candidate square still allows every finite continuation of the scalar digits. Thus further individual descents alone cannot force the value by that argument.

## Input and normalization

Keep the least positive real period of [13.6](../normalization/README.md). For any candidate $u\in\mathbf Z_3$ let $s_n$ denote an integer representative modulo $M_n=3^n$. Write $u$ for the prospective scalar in $A=uR$ with $R^+$ a unit. All claims concerning the actual curve are subject to this identification. In the formal statements only integer congruences occur.

`supplied` uses the [13.8 values](../precision/extended.json) as literals. For every integer $c$, the two comparisons

$$
134448320414\equiv c\cdot67224160207,\qquad
277857357900\equiv c\cdot138928678950\pmod {3^{24}}
$$

hold together exactly when $c\equiv2\bmod 3^{24}$. The first multiplier is prime to 3. This certifies uniqueness for the supplied residues. The analytic and regulator calculations remain external. Nothing in the arguments below needs access to their next trits.

## Two sharp size bounds at one precision

Fix $n\ge1$, $M=3^n$. For positive odd $a,b$ with $3\nmid b$, write

$$
\operatorname{fits}(a,b) \iff M\mid 2a^2-2b^2 .
$$

If $u=2(a/b)^2$ and $s_n=2$, the pair fits. By `split`, either $2M\mid a-b$ or $2M\mid a+b$. Indeed 3 cannot divide both factors because $3\nmid 2b$. Cancel the factor prime to 3 and use oddness of $M$ and evenness of $a\pm b$.

* **Integral square.** For $b=1$ either $a=1$ or $a\ge2M-1$ by `gap`. The endpoint $2M-1$ works by `gap_sharp`. In particular if one independently knew $u/2$ to be a positive odd integer square smaller than $319065772306360321307521$, the 24-trit data would give $u=2$. This number is $(2\cdot3^{24}-1)^2$ by `cutoff`. Interpreting it as a conditional gap for the order of Sha requires the [extra conjectural inputs](../scalar/README.md#what-the-scalar-measures).
* **Rational square.** For $a,b\le M+1$, oddness gives $a,b\le M$. The difference is too small to be a nonzero multiple of $2M$. The sum can reach $2M$ only at $a=b=M$, which contradicts $3\nmid b$. Thus $a=b$ by `rigid`. The bound cannot increase to $M+2$. The pair $(M+2,M-2)$ satisfies $2a^2-2b^2=16M$ by `rigid_sharp`, so it passes at precision $n$ and fails at $n+1$. This also shows why the larger integral threshold cannot simply be applied to the numerator of a fraction.

These implications require independent size or structural information. Neither the congruence nor the primary-part calculations give that information.

## Rigidity from varying approximations

For all $n\ge n_0\ge1$ suppose $s_{n+1}\equiv s_n\bmod M_n$, with $s_{n_0}=2$. Taking this representative is allowed whenever the starting residue is 2. For each $n$, without assuming an exact rational square model, suppose there are positive odd integers $a_n,b_n$ prime to 3 with

$$
2a_n^2\equiv s_nb_n^2\pmod{M_n},
\qquad
\max(a_nb_{n+1},a_{n+1}b_n)\le M_n+1.
$$

The two cross products satisfy `fits` at $n$ by coherence and the two congruences. Apply rational rigidity to them. This gives the **integer identity**

$$
a_nb_{n+1}=a_{n+1}b_n.
$$

Thus adjacent fractions agree (`adjacent`). The first bound also implies $a_{n_0},b_{n_0}\le M_{n_0}+1$ because each next factor is positive. The starting fraction therefore equals 1. Induction and cancellation of $b_n^2$ give $s_n\equiv2\bmod M_n$ for every $n$ (`stream`, indexed by $n=N+k+1$). In the inverse limit this means $u=2$.

A concrete target is a construction for all $n\ge24$ with $H_n=\max(a_n,b_n)$ satisfying $H_n H_{n+1}\le3^n+1$. The arithmetic difficulty lies in controlling the size. The existence of some representatives without such a bound is automatic by the next result.

## Arbitrary blocks survive finite prime exclusions

Let $S$ be any finite list of primes other than 3. For **every** $k\ge1$, integer $c\equiv2\bmod3$ and nonnegative lower bound $L$, `flexible` proves that some odd $j>L$ satisfies

$$
j\equiv1\bmod3,\quad j^2\equiv1\bmod p\quad(p\in S),\qquad
2j^2\equiv c\bmod 3^k.
$$

In fact the proof works for any finite list of integers prime to 3. Take $D=\prod_{p\in S} p^2$, so $D\equiv1\bmod3$. Start with $j=1+6D(L+1)$. At modulus $m=3^r$, $r\ge1$, write $2j^2-c=mh$. Set $t=h\bmod3$, $j'=j+2mDt$. The new error divided by $m$ is

$$
h+8jDt+8mD^2t^2\equiv h-t\equiv0\bmod3.
$$

The lift preserves every prime exclusion, oddness and the lower bound. This gives the next digit and iterates without a cutoff. In particular take $c=2+3^{24}z$ and $k=24+r$ with arbitrary $z$ and $r\ge1$. Even a candidate order restricted to odd squares coprime to every tested prime can simulate any prescribed next $r$ digits of the scalar. The witnesses may grow with $k$. The construction makes no claim that any such integer occurs as the order of Sha for this curve.

## Reproduction and formal scope

From the repository root run

```sh
(cd lean && lean -DwarningAsError=true ../research/cyclotomic/rigidity/Unit.lean)
```

The standalone file imports `Std` on the repository pin Lean 4.30.0. All 18 `#print axioms` checks used at most `propext`, `Classical.choice` and `Quot.sound`. There are no formal assumptions about the curve, BSD or the finiteness of Sha. The exact interpretation in $\mathbf Z_3$ uses the elementary inverse-limit property outside Lean. The existing Lean project is unchanged.
