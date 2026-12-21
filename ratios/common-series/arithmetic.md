# Arithmetic on the two limiting Witt families

[3-adic profiles](adic.md) · [Reproduction](arithmetic.py) · [Test output](arithmetic-results.txt)

**Status.** Here is a direct construction and proof for the series model in the [previous note](adic.md). The identification of those profiles with limits of the genuine 121 block families still depends on the proposed common-series estimates. This work has not been verified in Lean.

## Result

A profile $Y(t)$ encodes the scaled ratio $q=9e/d$. From $Y$ and three fixed bases we can compute a series $C_Y(X)$ with constant term one, without first recovering the 3-adic integer. On valid inputs the answer is $(1+X)^q$. The construction identifies both representations of any number in the overlap.

The operations on the resulting series are

$$
 \boxed{C_{q+p}=C_q C_p,\qquad C_{qp}(X)=C_q(C_p(X)-1).}
$$

Thus on the zero-constant series $L_q=C_q-1$, multiplication of the encoded numbers is ordinary function composition. Addition is $L_q+L_p+L_qL_p$. Both operations return to the original profiles by a choice of output family and a series reversion. Sections 4 and 5 explain why we need to identify duplicate representatives and change variables.

This is the classical multiplicative formal group. See [Lurie, Lecture 12, Examples 4 and 16](https://people.math.harvard.edu/~lurie/252xnotes/Lecture12.pdf) and [Formal Groups of Height One, Proposition 1](https://math.mit.edu/~hrm/manuscripts/bording-school.pdf). The specific question here is how to transform the Atlas profiles into those endomorphisms, handle the two routes and control precision on return.

## 1. Eliminate the exponent

Work over $\mathbb F_3$. The previous note gives $Y=H_r^\lambda$ with $\lambda$ a 3-adic unit. The three series $H_r$ are fixed independently of the input. Put $f(v)=(v^2-1)/3\bmod3$ for units. The constants are

| Family | $A$ | $B$ | $s$ | Formula |
|---|---:|---:|---:|---|
| E | 18 | 1 | 2 | $q=18-1/\lambda$ |
| F | 16 | 4 | 0 | $q=16-4/\lambda$ |

In both cases $q=A-B/\lambda$ and $r=f(\lambda)+s\bmod3$. We use $f(vw)=f(v)+f(w)$, immediate on multiplying $v^2,w^2$ modulo nine.

Read $\alpha=[t^{324}]Y$ and $\beta=[t^{378}]Y$. Then $r=-\beta/(\alpha+\beta)$ by the earlier two-coefficient calculation. Next compute the unique series $P$ solving

$$
 P(Y(t)-1)=H_r(t).
$$

This is **expansion in powers of $Y-1$**. If $D=o_t(Y-1)$ and $c$ is its leading coefficient, subtract the terms already determined. Divide the coefficient of degree $iD$ of the remainder by $c^i$ to get $[X^i]P$. The distinct leading orders prove uniqueness. Existence on our inputs follows from $P=(1+X)^{1/\lambda}$. The order $D$ is 324 for $r=0,1$ and 378 for $r=2$. No compositional inverse of $Y-1$ in $t$ is needed.

For any $P=(1+X)^\mu$ with unit exponent, let $h=[X]P$ and $j=[X^3]P$ as digits in $\{0,1,2\}$. By Frobenius, $\mu\equiv h+3j\bmod9$, so

$$
 \operatorname{tag}(P)=\frac{h^2-1}{3}+2hj\bmod3=f(\mu).
$$

Hence $r+\operatorname{tag}(P)=s$ selects the family. A residue of 1 fails this test. Only a bounded initial part is read to make that choice.

Now compute

$$
 \boxed{C_Y(X)=\frac{(1+X)^A}{P(X)^B}.}
$$

Equivalently, $C_Y$ is characterized directly by $C_Y(Y-1)=Y^A/H_r^B$. Substituting the model proves $C_Y=(1+X)^q$. All divisions here are ordinary power series divisions by units.

### Which series belong?

The normalized image consists exactly of units $C(0)=1$ satisfying

$$
 C(X+Z+XZ)=C(X)C(Z).
$$

The forward implication follows for nonnegative integer powers and passes to 3-adic limits. Conversely differentiate in $Z$ at zero to get $(1+X)C'(X)=C'(0)C(X)$. Divide by $(1+X)^h$ for the digit $h=C'(0)$. The quotient has derivative zero, so equals $V(X^3)$. Frobenius and injectivity of substitution by $X^3,Z^3$ give the same identity for $V$. Iterating constructs the unique exponent, one trit at a time. Both families together attain every exponent by Section 2 below.

This gives a full membership criterion for an arbitrary candidate $Y(0)=1$ as well. Require the initial coefficient test, exact existence of $P$ with nonzero linear term, the displayed functional equation for $P$, and a valid family tag. Then $H_r=Y^\mu$ for a unit $\mu$, so $Y=H_r^{1/\mu}$ with the required label. These are infinite conditions. The numerical checks use promised profiles.

## 2. Return to a limiting profile

Given a normalized $C$, choose F if $[X]C=0$, E if $[X]C=1$ and either family if $[X]C=2$. The test script chooses E on the overlap. Set

$$
 W=(1+X)^A/C,\qquad
 r=s-\operatorname{tag}(W)+\operatorname{tag}((1+X)^B)\pmod3.
$$

The choice ensures $[X]W\ne0$. Use the compositional inverse of $W-1$ to return

$$
 \boxed{Y=1+(W-1)^{\langle-1\rangle}(H_r^B-1).}
$$

Indeed $W=(1+X)^{A-q}$ and $\lambda=B/(A-q)$ is a unit. The label formula gives $r=s+f(\lambda)$. The unique solution of $W(Y-1)=H_r^B$ is $H_r^\lambda$. This proves both the return law and the coverage assertion. The algorithm needs only expansion, unit arithmetic, two low coefficients for the tag, composition and reversion.

## 3. Arithmetic and the case of 17

The two laws in the introduction follow first for nonnegative integer exponents, then by continuity. Additive negation is ordinary unit inversion. The multiplicative inverse of a 3-adic unit corresponds to compositional inversion of $L_q$.

Three copies of the same number give $C_{3q}=C_q^3=C_q(X^3)$. In particular $L_1=X,\ L_3=X^3,\ L_9=X^9$. For distinct numbers the exact normalized distance law is

$$
 o_X(C_q-C_p)=3^{v_3(q-p)}.
$$

Factor out $C_p$ and use Frobenius on the difference of exponents. A remaining unit exponent gives a nonzero linear coefficient. Thus the normalized series through degree $3^{m-1}$ determine precisely $q\bmod 3^m$ for $m\ge1$.

At 17 the two inputs are $H_2$ and $H_2^{-4}$. Their $P$ series have exponents 1 and $-1/4$, so the two formulas for $C$ both give $(1+X)^{17}$. In characteristic three this is $(1+X)^2(1+X^3)^2(1+X^9)$. Using any of the four input pairs gives the same outputs

| Operation on scaled numbers | Result | Unique output | Direct identity |
|---|---:|---|---|
| $17+17$ | 34 | $H_1^{-1/16}$ | $Y^{16}H_1=1$ |
| $17\cdot17$ | 289 | $H_2^{-1/271}$ | $Y^{271}H_2=1$ |

### The actual ratio and division by three

Scaling matters. The last row multiplies two **scaled** numbers. The product of the original ratios $17/9$ and $17/9$ is $289/81$, outside $9^{-1}\mathbb Z_3$. Addition stays in that set, and a product of two ratios stays there exactly when $9\mid qp$ for the two scaled numbers $q,p$.

To work directly with the original ratios, allow fractional exponents with a bounded power of three as common denominator. Write

$$
 L_{a/3^j}(X)=L_a(X^{1/3^j}),\qquad a\in\mathbb Z_3.
$$

Replacing $(a,j)$ by $(3a,j+1)$ gives the same series by Frobenius. The same addition and composition laws hold by passing to a common denominator for addition and using $L_a(X)^{1/3}=L_a(X^{1/3})$ for composition. In particular $L_{1/3}=X^{1/3}$ inverts $L_3=X^3$ under composition. Every nonzero element is a power of three times a unit, so these operations give a copy of $\mathbb Q_3$. This enlarges the function space. The original limiting ratios themselves give only the ball $9^{-1}\mathbb Z_3$.

## 4. Why the overlap requires a choice

Equivalent profiles are those with equal $C$. The quotient has the ring operations above. Equivalently choose one representative per number, e.g. E on the overlap. The excluded representative still works as an input and gives the same output. On all raw inputs, adding zero by this rule selects the chosen representative.

In fact **no group law on all the distinct raw profiles** can project to addition of the scaled numbers. Zero has only one representative. A group homomorphism would have trivial kernel, hence would be injective, contradicting the two representatives of 17. The same obstruction applies even to a monoid with an identity, since a lift of the opposite number would supply both inverses. It is possible to return all valid representatives as a set.

## 5. Why a change of variable is needed

Write $Y_v(q)$ for the original profile on route $v$. A fixed expression built from sums, products, unit reciprocals and compositions at zero in $\mathbb F_3[[t]]$ respects reduction modulo each $t^n$. Such an expression cannot implement even translation by 2 on the profiles.

Indeed $Y_E(1)$ and $Y_F(8)$ have base $H_2$ and exponents 8 and 5 modulo nine. Their difference starts at $3\cdot378=1134$. After adding 2 the answers are uniquely $Y_F(3)$ and $Y_E(10)$. Their coefficients at 324 are 1 and 0. The output difference starts at 324. Multiplication by 3 gives the same loss with $Y_F(3)$ and $Y_F(24)$. These examples are independent of the output convention.

For the stated convention the ratio $324/1134=2/7$ is sharp for both operations. Measure the input by the smaller order of the two changes. Up to 1134 the output contact is at least 324. Above 1134 each changed input shares its base and exponent modulo nine with its comparison point, hence also its family. This follows by the first two coefficients, then $o_t(H_r^\lambda-H_r^{\lambda'})=D\,3^{v_3(\lambda-\lambda')}$. Within that family $v_3(q-q')=v_3(\lambda-\lambda')$. Let $m\ge2$ be the smaller valuation of the number changes, ignoring identical inputs. The smaller input contact is at most $378\cdot3^m$. Addition and multiplication preserve agreement modulo $3^m$. The chosen outputs have the same family and base as one another, so their contact is at least $324\cdot3^m$.

This stronger high-precision bound $6/7$ is also sharp. Translating $1,1+3^m$ by 2 takes base $H_2$ to $H_0$ on both outputs for $m\ge2$. The loss in absolute degrees grows like $54\cdot3^m$. Even allowing a fixed number of extra input coefficients cannot suffice. The expansion in Section 1 supplies the needed change of precision.

## 6. A direct addition identity among the original profiles

Here the arithmetic also gives identities that can be checked **in the original variable** without the normalization algorithm. Subscripts on $F_k,E_k$ in this section are block levels. Use $P=2^k$ on ordinary levels, extending it by parity and the 3-adic parameter as in the [profile note](adic.md). Incrementing the level by $j$ multiplies $P$ by $T=2^j$ and increments the residue of the level by $j$.

### An observation from the finite words

Using the block orders, the scaled numbers at $F_6,F_7,E_7$ are $255/16,511/32,1151/64$. Thus

$$
 q(F_6)+q(F_7)-q(E_7)=\frac{891}{64}=\frac{11\cdot 3^4}{64}.
$$

The three actual finite words give compatible profile coefficients through degree 10,206. After normalization they give $21+59=80\bmod81$. The first difference of the **ideal normalized series** is at $X^{81}$ with coefficient $-1$, computed from the exact ratios. The finite-word test only requests normalized coefficients through $X^{27}$.

### All positive offsets

For an integer $j\ge1$ consider the equation $q(F_k)+q(F_{k+j})=q(E_{k+j})$. The difference is

$$
 14-\frac{4+2/T}{P}.
$$

There is a unique possible solution $P=(2+1/T)/7$. For even $j$ this is divisible by three and hence impossible. For odd $j$ it is a unit congruent to 1 modulo three. The parameter bijection gives exactly one solution on the even chart and none on the odd chart. No positive ordinary $k$ solves it since the required rational $P$ is less than one in the real topology.

For $j=1$ we need $2^k=5/14$ in the even chart. Equivalently $14\cdot2^k=5\bmod 3^m$ has exactly one solution modulo $2\cdot3^{m-1}$. Each step tests three lifts and keeps one.

| Precision $m$ | Least nonnegative level residue |
|---|---:|
| 1–2 | 0 |
| 3–4 | 6 |
| 5–6 | 114 |
| 7–9 | 600 |
| 10 | 26,844 |
| 11 | 66,210 |
| 12 | 184,308 |

These residues converge 3-adically and grow without bound. The corresponding genuine word profiles thus converge under the assumptions of the previous note.

### Why the three bases meet

Write $a=k\bmod3$ on this even chart, and let $U,V,Z$ be the limiting profiles of $F_k,F_{k+j},E_{k+j}$. They equal

$$
 U=H_a^P,\qquad V=H_{a+j}^{TP},\qquad Z=H_{a+j+1}^{TP/2}
$$

with indices modulo three. For $j\equiv1\bmod6$ all three bases occur. From the earlier construction $H_r=G_r^{54}$ where $G_r$ is affine in $r$. Thus the principal square roots satisfy

$$
 H_0^{1/2}+H_1^{1/2}+H_2^{1/2}
 =G_0^{27}+G_1^{27}+G_2^{27}=0
$$

by Frobenius. Substituting yields the raw series identity

$$
 \boxed{Z=\left(-U^{1/(2P)}-V^{1/(2TP)}\right)^{TP}.}
$$

The inner series has constant term $-2=1$. For $j\equiv3\bmod6$ we instead have $V=U^T$. For $j\equiv5\bmod6$ the result itself is $Z=U^{T/2}$. The root relation is an identity of the bases independent of the arithmetic equation. It implements the requested sum on these particular triples because of the choice of $P$.

At $j=1$ the level is $0\bmod3$ and the three scaled numbers are $24/5,52/5,76/5$. The original ratios are therefore $8/15,52/45,76/45$ as 3-adic limits. The explicit formula is

$$
 \boxed{
 U=H_0^{5/14},\quad V=H_1^{5/7},\quad
 Z=H_2^{5/14}
 =\left(-U^{7/5}-V^{7/10}\right)^{5/7}.}
$$

These rational values refer to 3-adic limits. The real sequence of finite word ratios behaves differently. In particular the first value does not assert a finite word realizing $8/15$.

## 7. Reproduction and precision limits

Use Python 3.10+, C++17 and GMP from this directory.

~~~sh
g++ -std=c++17 -O3 ghost.cpp -lgmp -o /tmp/atlas-ghost
python3 arithmetic.py --driver /tmp/atlas-ghost --words
~~~

The [program](arithmetic.py) computes the bases from two independent prefix levels, checks both expansions and solves the reversion coefficient by coefficient. Its arithmetic routines use no decoded $q$. The comparison side uses the previous exponent encoder and modular arithmetic as a reference. The [output](arithmetic-results.txt) covers every ordered pair of 108 profiles at precision 81, including all representations of the overlap. All 11,664 sums and 11,664 products agree. The offset experiment checks the first 54 gaps, including nine three-base identities.

Here $H_r$ and the test inputs are stored in $u=t^{27}$ through $u^{519}$. Computing through $X^{27}$ requires input through $t^{27D}$, hence at most $t^{10206}$. On return the first omitted term of the reversion can contribute no earlier than $28D$, giving a uniform comparison through $t^{9071}$. An agreement test through that output degree alone need not determine all four trits. We separately check the normalized coefficients through $X^{27}$.

The optional word test builds actual $R$ by integer ghosts and unit division in $t$, checking the full interval including degrees off the $u$ lattice. The finite words at $F_5,E_6$ already depart from their profiles at 3,456 and 6,912. Those at $F_6,E_7,F_7$ agree through the required 10,206. All nine ordered sums and nine ordered products of these latter truncated inputs pass. These are finite-precision comparisons. The exact arithmetic lives on the limiting functions and establishes no closure statement about finite words.
