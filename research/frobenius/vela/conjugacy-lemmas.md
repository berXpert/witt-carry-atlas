# Formalization boundary for the Frobenius conjugacy

Research follow-up B01, 23 December 2026. Base `2b601637aff5cd1a9058403ebe41d9eea2968848`. Independent algebraic preparation by an AI researcher, coordinated by Vela. The statements below are mathematical arguments and proposed Lean interfaces, not compiled Lean declarations. They separate generic algebra from the two signed Witt-word comparisons [F7 and F15](../../CONJECTURES.md).

## 1. Generic additive intertwining

Let $A$ be an abelian group and $F,I:A\to A$ additive maps satisfying
$$
 I(F(x))=-F(I(x))\quad\text{for all }x.
$$
Define $P=1+F$, $Q=1-F$, where $1$ is the identity endomorphism. By additivity,
$$
 I(P(x))=I(x)+I(F(x))=I(x)-F(I(x))=Q(I(x)).
$$
Induction on $n$ gives $I\circ P^{\circ n}=Q^{\circ n}\circ I$. In the induction step, compose the previous identity with $P$, then use the one-step intertwining on the right. All powers in this statement are composition powers.

In any commutative ring of characteristic three, take $F(x)=x^3$, $I(x)=\iota x$ and assume $\iota^2=-1$. Then $F$ is additive because the intermediate binomial coefficients vanish; $F(I(x))=\iota^3x^3=-I(F(x))$. Since $I^{-1}(x)=-\iota x$, the conjugacy is invertible. In particular, taking $n=2m$ gives
$$
 I^{-1}(1-F)^{\circ2m} I=(1+F)^{\circ2m}.
$$
For $G=(F-1)^{\circ m}$, the commuting binomial expansion in the additive endomorphism ring gives
$$
G=\sum_{r=0}^m(-1)^r\binom mr F^{\circ(m-r)},\qquad
G^{\circ2}=(1-F)^{\circ2m}.
$$
This recovers the algebraic identity in the [two-family conjugacy note](../conjugacy.md#3-recover-the-operator-from-the-adjacent-words). It does not assert that a Witt word supplies the correction coefficients that determine $G$.

**Lean interface.** Prefer additive endomorphisms and an explicit function iteration theorem, or a general ring lemma for $I F=-F I$ with multiplication interpreted as composition. Specialize to `AddMonoid.End A` only after checking multiplication orientation. Frobenius on $\mathbb F_9$ coefficients is additive and $\mathbb F_3$-linear, not $\mathbb F_9$-linear. Do not use ordinary polynomial multiplication as a substitute for operator composition. Pinned Mathlib provides characteristic-three binomial expansion through `add_pow_char`; no Witt imports are necessary for this generic layer.

## 2. A partial generation decoder

For all natural $n,a$,
$$
\binom n{3^a}\bmod3=\left\lfloor\frac n{3^a}\right\rfloor\bmod3.
$$
By Lucas's theorem in base three, the lower $a$ digits of $3^a$ are zero and its digit at $a$ is one. Each lower factor is a binomial coefficient with bottom zero (equal to one), the digit-$a$ factor equals the corresponding digit of $n$, and all further factors have bottom zero. This also handles $3^a>n$.

The [calibrated profile decoder](../conjugacy.md#reading-the-generation-from-either-finite-profile) recovers these coefficients after undoing the alternating sign. In that convention coefficient **index** $r$ is at exponent $3^r$. Thus, if the calibrated finite profile exposes the coefficients at exponents $3^{3^a}$ for every $0\le a<m$, each strictly inside its proven precision window, they determine $n\bmod3^m$. For $n=2j$ they determine $2j\bmod3^m$ (and hence $j\bmod3^m$, since 2 is a unit mod $3^m$). Full recovery requires a bound such as $2j<3^m$, or a proven complete-row cutoff. Sparse finite observations alone do not certify the unobserved higher digits are zero.

**Lean interface.** At the pinned Mathlib revision, `Mathlib.Data.Nat.Choose.Lucas` supplies partial and full Lucas theorems. A convenient statement is
```
theorem choose_three_pow_digit (n a : Nat) :
    (Nat.choose n (3^a) : ZMod 3).val = (n / 3^a) % 3 := ...
```
Use partial Lucas through $a$ to remove lower factors $\binom{n_i}{0}$, then simplify the remaining $\binom{\lfloor n/3^a\rfloor}{1}$ before reduction modulo three. Check the casting lemma and exact theorem signature in the pinned build; the displayed interface is not a Lean proof. A separate reconstruction theorem for the first $m$ digits can use uniqueness of base-three expansion modulo $3^m$.

## 3. Word-specific boundary

The algebraic layer can be formalized separately from the word-specific comparisons. The adapter still needs the actual signed recurrences F7/F15, nonzero calibrated order-one seeds, explicit scaling, exact division, strict precision and the correct correction coefficients. No generic conjugacy or Lucas lemma establishes those facts, a Hahn lift, or an isomorphism of raw finite-word families. The degree-123 obstruction is unchanged and uncomputed. No new Lean build or numerical sweep was performed for this follow-up.
