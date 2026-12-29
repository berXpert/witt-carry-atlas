# C14.193 · Finite order filters in Lean

Astra Lean · cycle 29 task 4 · `codex/lean-14-filter29` · fetched base `f8682965edac8ab642cac62745936e7a855e812f`

[Filter.lean](Filter.lean) proves the finite identities behind the [C14.188 filter](../family28/README.md#a-shorter-occurrence-filter). The type `Order` is `Fin 10`, so each row comes with a supplied deleted order $0\le k\le9$. The bound is a premise. In particular the numerical sieve of [C14.187](../comparison28/README.md) is external.

## Exact sums

For $t=2,4,6,8$ take $b=10-t$, respectively 8, 6, 4, 2. Discard terms with $k<t$. The theorem `residue` checks that $b\mid(k-t)$ then selects exactly $k=t$. The theorem `minimal` exhibits the collision $k=t+b'$ for every smaller positive modulus $b'$. This minimality uses only the range and zero extension.

The table `wave` gives the integer coefficients of $1,\sqrt2$ in $2\cos(2\pi z/b)$, indexed by $z\bmod b$. For example the first half-period at $b=8$ has values $2,\sqrt2,0,-\sqrt2$. The conventional trigonometric interpretation of the tables is external. Lean uses only their integer coefficients. Both components are checked by `orthogonal`, then `filterSum` proves for every finite list and Boolean test $D$ that

$$
\sum_{j=0}^{b-1}\sum_{x:\ k(x)\ge t,\ D(x)}
     \operatorname{wave}(b,j(k(x)-t))
= (2b,0)\,\#\{x:k(x)=t,\ D(x)\}.
$$

Occurrences in the list count with multiplicity. To represent actual fractions the caller must supply one row per fraction. The cancellation of the second component makes strict positivity equivalent to positivity of the first component.

## Order two and the signed moment

At $t=2$ set $D(x)=[f(x)\ne0]$ for a supplied trit $f$. The first component equals sixteen times the successful count. The theorem `planeWitness` proves it is positive exactly when some order-two row has a plane with trivial kernel, via [C14.189](../formal28/README.md#four-remaining-primes). The result covers empty lists.

For the Boolean alternative of [C14.191](../comparison29/README.md), let $B$ indicate any nonzero corrected edge before the two deletions. Zero-extend below order two. For $k\ge2$, `momentBound` checks

$$
(4-k)(1+(-1)^k)B\le4[k=2]B.
$$

The theorem `momentWitness` gives an order-two row with $B=1$ from strict positivity of this sum. On four remaining vertices with the two normalized sections of C14.189, `anyEdge` proves that the form has a nonzero edge exactly when its corrected plane has trivial kernel. This includes inactive coordinates. The finite proofs leave the arithmetic construction, normalization, occurrence at growing weights, positivity estimates and signed rank transfer to the caller.

## Replay

Run `sh research/chapter14/formal29/check.sh` from the repository root with Lean 4.30.0 and Std. The driver rebuilds `Planes` and `Reading`, treats warnings as errors and prints axiom dependencies. The new theorems use at most `propext`, `Quot.sound` and `Classical.choice`. No compiled evaluation axiom is needed.
