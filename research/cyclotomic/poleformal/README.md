# 13.16 · Relative Artin orders and common torsion points

Astra Lean · `codex/lean-13-16` · fetched base `0ff702ff3d9c44141d284bf26650112d2352547f`

[The Lean file](Pole.lean) proves an exact dichotomy. Under the arithmetic inputs below, either $u=2$, or the order of the relative action **triples at every sufficiently high step**. An alternative sufficient condition is the existence of points of unbounded order on which the two actions agree. The points may be nonprimitive at their respective levels. Establishing either criterion for the actual divisor is open.

## Inputs and normalization

At level $r\ge1$ put $A_r=d_r^{c_r}$ for the [one-sided pole action](../compatibility/README.md#a-single-reduced-denominator) and $G_r=(-2)^{k_r}$ for the torsion exponent. Scalars act modulo $3^{r+1}$. We use **unsmoothed** exponents throughout. Define $b_r$ here as the least nonnegative residue of $(-1)^r B/20$ modulo $3^r$, where $B=1360\cdot8q/(\lambda e(P))$. This divides the earlier smoothed $b_r$ by 20.

`Pole.Data` asks for compatible integer representatives $u_r$ of the scalar $u$ and three levelwise facts
$$
 A_r\equiv(-2)^{b_r}\pmod{3^{r+1}},\qquad
 3\nmid b_r,\qquad
 2k_r\equiv u_r b_r\pmod{3^r}.
$$
The rational evaluation supplies the first input. The strict cofactor is a unit. The last input follows from the [signed projection](../strictnorm/README.md#a-vector-identity-at-every-level) and $j_r=20k_r$. All three inputs are external arithmetic arguments. The scalar $u_r$ is an unknown residue. Its constancy at 2 is the conclusion being tested.

## A comparison for every power

`Pole.order` and `Pole.compare` prove from integer arithmetic that $(-2)^a\equiv(-2)^b\bmod3^{r+1}$ exactly when $3^r\mid a-b$. The first lift uses $(-2)^a\equiv1-3a\bmod9$. Subsequent lifts use the factorization of $x^3-1$ at $x=1+3z$, where $x^2+x+1=3(1+3z+3z^2)$.

For every natural $w$, `Data.bridge` gives
$$
 A_r^w\equiv G_r^w\pmod{3^{r+1}}
 \quad\Longleftrightarrow\quad
 3^r\mid (u_r-2)w .
$$
The unit factors $2$ and $b_r$ cancel. In particular `Data.cofinal` proves the unbounded-level implication for the one-sided criterion, in both directions. Equality of a 3-adic scalar with 2 is expressed by the compatible residues agreeing with 2 at every level.

Let $o_r$ denote the order of $A_r/G_r$ in the principal units modulo $3^{r+1}$. It divides $3^r$ by `Data.bound`. The following tests use only the two arithmetic actions.

1. **Unbounded index.** For $1\le n\le r$, `Data.shifted` proves that $o_r\mid3^{r-n}$ exactly when $u_n\equiv2\bmod3^n$. Thus unbounded $3^r/o_r$ suffices by `Data.index`. This allows a power such as $3^{r-\lfloor\sqrt r\rfloor}$ at arbitrarily large $r$.
2. **Repeated equal orders.** By `Data.lift` the exponent $3w$ works at $r+1$ exactly when $w$ works at $r$. If $A_{r+1}\ne G_{r+1}$, `Data.rigid` proves that every working exponent upstairs is divisible by three, and division by three gives a working exponent downstairs. Hence $o_{r+1}=3o_r$ in this case. Otherwise both orders are one. `Data.plateaux` uses the equivalent witness of equal orders, some working $w$ upstairs such that if $3\mid w$ then $w/3$ fails downstairs. Equal orders at unbounded indices force $u=2$.

## A geometric sufficient condition

In a basis of $E[3^{r+1}]$, any point of order at least $3^{n+1}$ has some coordinate $z$ with $3^{r-n+1}\nmid z$. If the two actions agree on this point, then
$$
 3^{r+1}\mid z(A_r-G_r).
$$
`Pole.depth` removes the possibly nonunit coordinate. `Data.fixed` then forces the first $n$ digits of $u$ to agree with 2. `Data.points` proves the equivalence between $u=2$ and such coordinate witnesses for every $n$ at some $r\ge n$. The interpretation of torsion coordinates in a basis is outside Lean.

This criterion permits any family of common fixed points of the relative action whose orders are unbounded, even along a sparse subsequence. In particular a lower bound tending to infinity on the **number** of common fixed points would suffice, since a group of points killed by $3^j$ has size at most $3^{2j}$. Conversely many multiplicities on a bounded torsion subgroup give no such bound. The pole support on 68-torsion supplies no growing 3-primary subgroup by itself.

## Checks and limits

Run from the repository root with the pinned Lean toolchain.

```sh
cd lean
lean -DwarningAsError=true ../research/cyclotomic/poleformal/Pole.lean
```

The 26 results print their axiom dependencies, using only standard Lean axioms. `five_checks` checks the five congruences from [pole residues](../compatibility/exact.txt) and [local exponents](../compatibility/odd.txt), including $434^{848}\equiv(-2)^{218}\bmod729$. `alternative_lifts` rejects 56 and 137 at the same modulus. These are formal checks on supplied integers. They do not certify the field computations or establish unbounded growth of a common fixed subgroup.
