# Reconstruction minors at every size

Base `e5074cf83ce1ec52b608ad8c166fa1b21f1eb0be`. Written proof and
[finite checks](check.py), separate from the [Lean reduction](../formal/README.md).
This audit of [universal independence](../independence/README.md)
also determines all ranks obtained by reading from the high end.

## Results

Order words and exponent vectors by the integer
$\sum_{i=1}^n a_i p^{i-1}$, with the **first digit least significant**.
For $m=n+1$ and $a\ne0$ let r be its first nonzero position and set

$$
W(a)=\sum_i a_i(p^i-1),\quad L_m(a)=1+W(a)+(p-1)(m-r),
\quad \lambda_m(a)=(-1)^{m-r}/a_r.
$$

For zero put $L_m(0)=1$, $\lambda_m(0)=-1$. Read coefficients in
descending degree, starting at $p^m-1$. After losses through D let M
be the number of scheduled losses $L_m(a)\le D$.

* The rank at every cut j is $\min(p^j,M)$. Reading only the M
  scheduled coefficients gives the same ranks.
* On the first M words, the square minor at these M coefficients has
  determinant $\prod_{a<M}(\lambda_m(a)\prod_i a_i!)$ in the prime
  field. Here $a<M$ uses the ordering above.
* There is an exact test for **every** choice of M words, given below.
  In particular after $M=p^j$ any one extension of each j-digit prefix
  works. Extra digits can be chosen separately for every prefix.

These statements concern linear recovery of superpositions of response
rows. The [Chapter 15 probes](../cost/README.md) identify individual
words with much fewer readings. Their sparse schedule omits intermediate
pivots, so this argument does not prove their middle-cut conjecture.

## Audit by a power lemma

Use the integral Witt polynomials $F_i$ of the independence proof,
reduced in the monic quotient by $X_j^p-X_j$. Work over the integers
there, allowing rational divisions in the ghost identity before taking
the final residue. The quotient preserves products and integral
coefficients. Evaluation at field elements takes place after reduction
modulo p.

Suppose the scheduled losses hold for $F_i$ with actual leading
coefficients u(a), including $u(0)=-1$. For any positive integer h and
nonzero a, the coefficient of its monomial in $F_i^h$ has, relative
to $h p^i$, loss and leading coefficient

$$
h-1+L_i(a),\qquad h(-1)^{h-1}u(a).
$$

Indeed, a product costs h plus the sum of its digit weights and a
positive surcharge $(p-1)(i-s)$ for each nonconstant digit factor
with first support s. Reduction cannot remove support and can only
decrease weight. One factor must start at the first support of a.
Equality requires just that one digit factor, with no reduction.
The other factors use their top digit-free coefficient. This gives h
choices and the claimed exact integer, even if p divides h.
For zero the loss is h and the coefficient is $(-1)^h$.

In the ghost summand at $i<m$ set $q=p^{m-i}$. For a nonzero target
a the summand cannot contribute if a uses a later digit than i.
Otherwise put $b=a_i$. Select b copies of $X_i$ from the q factors
and apply the lemma to $F_i^{q-b}$. The common multiplier is
$-\binom qb/q$. Selecting additional copies reducing to b strictly
increases the weight. The pure $X_i^q$ term is subtracted. The
minimal possible loss in this summand is therefore

$$
q+W(a)+(p-1)(i-r).
$$

This includes $r=i$, when only the digit-free power is needed. Since
$p^k>1+k(p-1)$ for $k>1$, only $i=m-1$ attains the claimed loss.
If $r=i$ the leading residue is
$-\binom pb(-1)^{p-b}/p=-1/b$ in the field, with division by p
performed first in the integers. If $r<i$ the multiplier of the
earlier leading coefficient is
$-\binom{p-1}b(-1)^{p-1-b}=-1$ modulo p, including $b=0$.
This proves the stated $\lambda_m$. The explicit digit-free term
starts at loss one with coefficient −1, while every power has loss
at least q. This also starts the induction.

## Rank and determinant

The losses increase strictly in the given order. At the last differing
position j the weight difference is at least
$p^j-1-(p-1)\sum_{i<j}(p^i-1)=j(p-1)$, greater than the largest
possible correction difference $(j-1)(p-1)$ for two nonzero vectors.
Thus the scheduled coefficient functions form a triangular basis of
the first M monomials with diagonal $\lambda_m$. All intermediate
readings lie in the same span.

At cut j, restricting a monomial to a suffix gives a scalar times
the prefix monomial, whose index is the original index modulo $p^j$.
The first $\min(p^j,M)$ prefix monomials occur already, independently
of suffix. This gives both rank bounds. In particular for $1\le j\le n$
the first loss cutoff attaining full prefix rank is exactly
$p^{j+1}-p+1+(p-1)(n-j)$, by substituting the all-maximal j-digit
exponents. At positive M the [line cost](../cost/README.md) follows
by summing $\log_2\min(p^j,M)$ over j.

For the square minor replace the first M monomials by the products
$\prod_i\prod_{h=0}^{a_i-1}(X_i-h)$. This unit triangular change
stays inside the first M monomials. Every earlier word has at least
one smaller digit, so the new evaluation matrix is triangular with
diagonal $\prod_i a_i!$. Multiplication of determinants gives the
formula.

## Which other word sets work?

Let $R_n(S,M)$ denote rank on any word set S for the first M scheduled
readings. It is zero at $M=0$ and $|S|$ at $M=p^n$. Otherwise write
$Q=p^{n-1}$ and $M=kQ+r$ with $0\le r<Q$. For each prefix x of length
$n-1$ let $c_x$ be its number of extensions in S. Then

$$
R_n(S,M)=\sum_x\min(k,c_x)+R_{n-1}(\{x:c_x>k\},r).
$$

The first k complete monomial blocks give arbitrary prefix functions
times powers of the last digit below k. On each fiber these have rank
$\min(k,c_x)$ by univariate interpolation. Modulo this span the kth
power contributes a nonzero vector exactly on fibers larger than k.
Its coefficient function ranges over the first r prefix monomials,
giving the recursion.

For $|S|=M$ we therefore require all fibers to have at least k words,
and at least r fibers to have more. Since only r extra words remain,
exactly r fibers have size $k+1$ and the rest have size k. These
conditions suffice precisely when the r larger prefixes pass the
same test recursively. The number of successful sets is

$$
N_n(M)=N_{n-1}(r)\binom pk^{Q-r}\binom p{k+1}^r,
\qquad N_n(0)=N_n(p^n)=1.
$$

For example, at $p=3,n=2,M=4$ one prefix must occur twice and the
other two once. There are 81 such sets among 126 possibilities.

Run `python3 research/chapter16/independence14/check.py` with assertions
enabled. It loads the earlier integer ghost generator, checks every
nested pivot and every high-degree cutoff at all cuts for lengths
1 through 5, 4, 2 and 2 at primes 2, 3, 5 and 7 respectively. For
tables of at most nine words it checks every subset at every M and
counts all invertible square minors with these fixed columns.
