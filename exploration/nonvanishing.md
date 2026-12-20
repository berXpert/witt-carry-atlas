# Milestone 04f · Why every normalized response survives

[Plan](../LEAN-PLAN.md) · [Original observation](../ternary/cancellation/cancellation.md#classification) · [Lean definitions](../lean/WittCarryAtlas/Witt/Experiment.lean)

**Status.** [04f is verified for every prime](../lean/STATUS.md#milestone-04f-results).
The [general proof](../lean/WittCarryAtlas/Witt/Nonvanishing.lean) also gives
[unconditional ternary sibling formulas](../lean/WittCarryAtlas/Ternary/FiniteSiblings.lean). It is independent of the descending-word conjecture and the 04e symmetry experiment.

## Read the polynomial from the other end

The first nonzero coefficient at zero can move when a carry cancels. The coefficient at the highest degree is fixed by the initial digit 1. For any prime $p$, any normalized input with constant digits $(1,a_1,a_2,\ldots)$, and any $n\ge1$, the change $U_n$ in coordinate $n$ after adding $[X]$ satisfies

$$
\deg U_n=p^n-1,\qquad [X^{p^n-1}]U_n=-1,\qquad U_n(0)=0.
$$

For $p=2$ the coefficient is $1$ in the field. In Lean, the highest coefficient is `leadingCoeff`. The orders $d,e$ use `trailingDegree`.

For instance, the ternary words 11 and 12 both have readout index 3. Their first surviving terms occur at degrees 5 and 4 respectively, but both end in $-X^{26}$. The empty word uses index 1.

## Integral proof

Choose integers lifting the digits, keeping $a_0=1$ exactly. Work in $\mathbb Z[X]$ and let $Y_i$ be the actual coordinates of the lifted Witt sum. Then $Y_0=1+X$. Write $N=p^n$. Additivity of the ghost component at $n$ gives

$$
p^n(Y_n-a_n)=1+X^N-(1+X)^N+
\sum_{i=1}^{n-1}p^i\left(a_i^{p^{n-i}}-Y_i^{p^{n-i}}\right).
$$

Induct strongly on $n$. For $1\le i<n$, the degree bound on $Y_i-a_i$ also bounds $Y_i$, since $a_i$ is constant. Hence

$$
\deg(Y_i^{p^{n-i}})\le (p^i-1)p^{n-i}
=N-p^{n-i}\le N-p<N-1.
$$

For $n=1$ the sum is empty. The two terms at degree $N$ cancel. At degree $N-1$ the only contribution is $-\binom{N}{N-1}=-N$. Compare coefficients and cancel the nonzero integer $p^n=N$ in $\mathbb Z$. This proves vanishing above $N-1$ and coefficient $-1$ there. The reduction map to $\mathbb F_p[X]$ preserves this coefficient and commutes with Witt addition. Evaluation at $X=0$ sends the perturbation to the zero vector, proving the constant term vanishes.

## Consequences for a word

With $n=|w|+1$, appending zero leaves the padded input unchanged and advances the readout by one. Thus $A(w)=U_n$ and $B(w)=U_{n+1}-U_n$. The degrees of the two terms in the difference are strictly separated. Consequently

$$
\deg A=p^n-1,\qquad \deg B=p^{n+1}-1,
\qquad 1\le d\le p^n-1,\quad 1\le e\le p^{n+1}-1.
$$

Both highest coefficients are $-1$. Neither response can vanish identically. A certificate that sees only zeros through a **smaller** cutoff still gives only a lower bound on the order. The result supplies a finite ceiling for adaptive precision.

## Original assignment (completed)

~~~text
After 04e, implement milestone 04f only. Read LEAN-PLAN.md, lean/STATUS.md
and exploration/nonvanishing.md. Inspect Witt/Experiment.lean,
Witt/Response.lean and the integral ghost machinery in Certificates/Ghost.lean.

Prove the highest-degree bound and coefficient over the integral lift,
then transport them to normalized genuine Witt words. Use a general prime
if practical. Complete the ternary case first if the general API is costly.
Prove A and B nonzero, finite positive d and e, and their explicit bounds.
Add convenient finite-order corollaries for the existing sibling results.
Keep the extended-order API and its general zero cases available.

Suggested location is lean/WittCarryAtlas/Witt/Nonvanishing.lean.
Keep the proof independent of finite certificates and the 04e conjectures.
Follow the shared build and audit rules, update lean/STATUS.md and report
exact hypotheses and any remaining general-prime obligations. Stop before 05.
~~~
