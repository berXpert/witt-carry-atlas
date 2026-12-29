# C14.181 · Symmetric bound and joint certificate in Lean

Astra Lean · cycle 26, task 4 · `codex/lean-14-sym26` · base `1b3f59581c2189e2aa73400ba966b4a021628b6a`

[Symmetric.lean](Symmetric.lean) formalizes the [C14.176 bound](../family25/README.md#exploratory-results) for six upper entries $a,b,c,d,e,f$ of a ternary alternating form. Let $s$ count nonzero entries and $h$ count nonzero products among $af,be,cd$. In signed integer arithmetic, `row` checks all 729 forms and proves

$$
\begin{aligned}
F&=4-4[h=1]+36[s=0],\\
D&=40-16s+4\binom{s}{2}-12h+8h(s-2)-4\binom{s}{4}\\
 &= F+20[s=1]+8[s=2,h=0],\\
4[\mathrm{Pf}=0]+36[s=0]&\le F\le D\le40.
\end{aligned}
$$

## Occurrence and success in one sum

For any list of optional forms, let $S$ retain exactly the `some` rows. Each `none` contributes zero and each retained form contributes $4-D$. Write $J$ for their sum, $Z$ for the number of zero forms in $S$ and $G$ for the number with nonzero Pfaffian. The list theorem `certificate` gives

$$
J+36Z\le4G.
$$

Thus `witness` gives $G>9Z$ and $G>0$ whenever $J>0$, covering the empty-selection boundary. With [C14.173](../formal24/README.md), `majorizes` bounds the enumerated kernel lines by $D$, and `sufficient` gives $\sum_S L<4|S|$ and $\sum_S H<49|S|$. The caller supplies the order-four selection and the normalized forms. The proof does not validate arithmetic inputs, classify unresolved rows or show positivity on a growing family.

## Four-position projections and sharpness

Each support of size $j$ has independent-trit mass $2^j/729$. The alternative assigns mass $w_j/729$ per support with $w=(9,0,0,18,0,54,36)$. The theorem `projections` sums over the two hidden bits for every choice of the four seen bits, allowing any list permutation preserving the multiset of bits. This includes any fixed placement of the hidden pair. Both projected masses, scaled by 729, equal $9\cdot2^j$ for $j$ seen nonzeros.

The function `realize` chooses signs on each support. With all products active it makes the three signed contributions equal. With exactly two it makes them cancel. The theorem `attains` checks support preservation, attainment of $F$ by the Pfaffian formula and equality $F=D$ on every positive-weight alternative support. Across the 64 supports, `extremizer` checks both total masses, both $D$ totals and the alternative's predicted line total, giving $2376/729=88/27$. The combinatorial observation that all terms of $D$ involve at most four positions is used externally to transfer the dual mean to other distributions with those projections. Arithmetic realization remains open.

## Replay and trust

From the repository root with Lean 4.30.0 and Std run

~~~sh
sh research/chapter14/formal26/check.sh
~~~

The driver rebuilds the dependencies in a temporary directory, treats warnings as errors and prints axiom dependencies. The new finite checks use kernel reduction. The polynomial, projection, extremizer, certificate and witness proofs use at most `propext`, `Quot.sound` and `Classical.choice`. Only `majorizes` and `sufficient` among the printed new theorems use C14.173's `native_decide` axiom for compiled line and plane enumeration.
