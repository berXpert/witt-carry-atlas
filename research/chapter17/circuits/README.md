# The cost of sharing Chapter 17’s three checks

**Four products are necessary for the published map. Three suffice for optimal quadratic protection. Two suffice with a cubic.** All minima count shared variable-by-variable products over the ternary field. The fixed-map lower bound is a direct proof. The optimization over alternative checks uses exact finite searches.

| Task | Formal polynomial cost | Function cost on all 81 inputs |
|---|---:|---:|
| Produce the three published outputs exactly | 4 | 4 |
| Choose any valid triple of degree at most two | 3 | 3 |
| Choose any valid triple of degree at most three | 2 | 2 |
| Choose any valid triple with no degree cap | 2 | 2 |
| Keep the full sum as one output, no degree cap | 2 | 2 |

For the last row, a two-product solution needs degree four. This statement concerns the two-product budget. The quadratic census excludes the full sum at every multiplication budget.

These minima use exactly the four designated readings. [Allowing context](../scaling/README.md) reduces the twelve-digit minimum to one product.

## Scope and data

The input is the ordered tuple $(a,b,c,d)$ of readings at degrees $(972,984,988,990)$. The source is [quadratic.md](https://github.com/berXpert/witt-carry-atlas/blob/42fbe51b15cd573f9f7675d1b48250d24b95b954/research/chapter17/protection/quadratic.md) at commit `42fbe51b15cd573f9f7675d1b48250d24b95b954`. The replay reads the existing [projection.tsv](https://github.com/berXpert/witt-carry-atlas/blob/42fbe51b15cd573f9f7675d1b48250d24b95b954/research/chapter17/protection/projection.tsv) and [witnesses.tsv](https://github.com/berXpert/witt-carry-atlas/blob/42fbe51b15cd573f9f7675d1b48250d24b95b954/research/chapter17/twelve/witnesses.tsv).

The 78 pairs involve 80 words and 38 different projected inputs. I checked their gaps, their projected differences and their original distances. Completeness for the entire twelve-digit window relies on the [published census](https://github.com/berXpert/witt-carry-atlas/blob/42fbe51b15cd573f9f7675d1b48250d24b95b954/research/chapter17/twelve/README.md). I did not regenerate the parent window.

For a pair at original distance $w$, count a hit when a check differs between the two endpoints. The distance is computed on the **whole original window**, even when some differing coordinates are outside the four inputs. For $r$ erasures, the first $r$ checks must satisfy

$$
w+\#\{\text{hits among the first }r\}>r.
$$

At three erasures the equivalent rule is at most $w-1$ misses. Deleting a check loses at most one hit, so the condition implies all smaller budgets in any output order. This justifies ignoring permutations. Constants and individual nonzero output scalings preserve hits. General invertible mixing of outputs can change hits and is never used as a search symmetry.

An arithmetic straight-line program may use arbitrary affine combinations, constants and fan-out for free. A product of two computed expressions costs one, including a square. No division, branching or table lookup is free. Formal equality means equality in the polynomial ring. Function equality means equality everywhere on the 81-point grid, equivalently modulo $x_i^3-x_i$ for each variable. Each function has a unique representative of individual degrees at most two by interpolation. Function degree below means the total degree of that representative. Validity of a replacement uses only the 78 pairs. Matching the published map only on the 38 projected inputs is a separate interpolation problem.

## Why the fixed triple costs four

Write $t=c^2+d^2$, $u=(a+b)d$, $v=b(b+d)$. The proposed schedule is

$$
 h_1=a-b+d+t,\qquad h_3=a+b+d+u+t,\qquad h_2=h_3-b+v.
$$

The last expression has mixed term $2bd=-bd$, as required. This costs four products. Modulo affine functions, the three outputs have classes $t,t+u+v,t+u$ in check order. They are independent, as seen from the coefficients of $c^2,ad,b^2$. The same coefficient test holds for functions by uniqueness of the reduced representative.

Suppose three gates suffice. The outputs belong to the affine span of the inputs and gates, meaning linear combinations plus a constant. Modulo affine functions the three gates must therefore span exactly the three-dimensional output space. In particular, **each gate’s value** equals an affine function plus a combination of $t,u,v$. This remains true even with arbitrarily nested products.

Restrict to $a=b=0$. Every gate is now affine in $c,d$ plus a multiple of $c^2+d^2$. Some gate must be nonaffine because the first output restricts to $d+c^2+d^2$. The earliest such gate multiplies two affine expressions on this plane. Its quadratic part must be a product of homogeneous linear forms and also a nonzero multiple of $c^2+d^2$. This is impossible. Any linear form vanishes at a nonzero point of the plane, while the sum of two squares only vanishes at the origin over $\mathbb F_3$. The product on this plane has degree at most two, so no finite-field reduction can change this argument. Thus both costs equal four.

## A one-sign change reaches the quadratic minimum

Keep the schedule above and substitute

$$
\boxed{t'=(d-c)(d+c)=d^2-c^2.}
$$

The resulting three outputs use the independent products $t',u,v$ at multiplicative depth one. They still have 5, 7 and 7 terms. Each output changes by $c^2$, since $-2=1$ in the field. Just 19 witness pairs see a change in their output differences. Two have distance one and their three nonzero differences reverse sign. The other 17 have distance three and each retains a hit. All distance-two comparisons stay unchanged.

Here are the direct hit counts. Each entry lists how many pairs received exactly one, two or three hits, respectively.

| Schedule | Distance 1 | Distance 2 | Distance 3 |
|---|---:|---:|---:|
| Published | 0, 0, 16 | 0, 16, 5 | 11, 15, 15 |
| Sign change | 0, 0, 16 | 0, 16, 5 | 9, 15, 17 |
| Cubic below | 0, 0, 16 | 0, 14, 7 | 8, 18, 15 |
| Quartic below | 0, 0, 16 | 0, 13, 8 | 9, 20, 12 |

### Complete quadratic census

Use coefficient order $a,b,c,d,a^2,ab,ac,ad,b^2,bc,bd,c^2,cd,d^2$. Enumerate all $3^{14}$ vectors, discarding constants by convention. Demand hits on all 16 distance-one pairs and normalize the first nonzero coefficient to one. This leaves 4,320 checks. Two checks are compatible if their distance-two miss sets are disjoint. There are 664,848 compatible unordered pairs allowing repetition. For each pair, intersect the two neighborhoods, then demand hits on their shared distance-three misses. Retain every nondecreasing completion. This yields 1,546,609 triples, involving 540 checks.

For **every** triple, all 13 projective combinations of its three homogeneous quadratic parts are nonzero. This proves independence modulo affine functions, so two gates cannot compute any such triple in either model. The test relies only on the final output degree bound, with no restriction on intermediate degrees.

Call a quadratic form split if it is a product of two linear forms over the base field, allowing a square. There are 40 projective linear forms and 820 unordered products. For each triple let $B$ be its three-dimensional space of quadratic parts. The split rank in this report means the dimension spanned by the split forms **inside** $B$.

| Split rank | All valid normalized triples | With 19 terms |
|---:|---:|---:|
| 0 | 809,061 | 23 |
| 1 | 584,798 | 54 |
| 2 | 140,963 | 58 |
| 3 | 11,787 | 19 |
| Total | 1,546,609 | 154 |

The minimum expanded term count is 19. Exactly 19 of these 154 triples have cost three. The remaining 135 have formal costs four for 131 triples and five for four triples. The next two sections justify the classification.

### Formal polynomial circuits

Take the homogeneous degree-two part of each successive product. For operands $P,Q$ it is
$$
P_0 Q_2 + Q_0 P_2 + P_1 Q_1.
$$
The first two terms use earlier quadratic parts. Each gate contributes at most one new split form, even if higher-degree terms cancel later. Conversely, any spanning list of split forms gives a circuit of that length. Thus the cost is the shortest list of split forms whose span contains $B$. Cost three is equivalent to split rank three.

To test cost four when the split rank is smaller, adjoin each projective split form $S\notin B$ in turn. Every split line in the resulting four-dimensional space has a representative either in $B$ or in $S+B$. Since $S$ is available, collect all $b\in B$ for which $b$ or $S+b$ is split. Their span must equal $B$, and this suffices. Conversely, any four-product cover must contain such an outside generator and span precisely the tested extension. This proves completeness of the extension test. For the four failures at 19 terms, membership in the span of
$$
 c^2,\quad d^2,\quad (a+b)d,\quad b(b+d),\quad ac
$$
gives a matching upper bound of five.

### Why the three-gate classification also holds for functions

A direct formal degree-two projection can fail for functions, since $x^3y=xy$ on the grid. Here the dimension-three condition gives a separate proof.

In a three-gate solution the gate classes span exactly the output space modulo affine functions. Thus every gate has a reduced representative of total degree at most two. After removing constants from operands, each gate multiplies $L+A$ and $M+D$, where $L,M$ are linear and $A,D$ are homogeneous quadratics from earlier gates. Removed terms only contribute affine functions and earlier gate classes.

If either quadratic vanishes, the only new quadratic contribution is $LM$. Cubics reduce to cubics and linears. Otherwise, the degree-four part of $AD$ must disappear on reduction. This is equivalent to vanishing in the graded quotient by $(x_i^3)$, which is invariant under invertible linear coordinate changes in characteristic three. Such changes also preserve the degree filtration of the function ring.

Diagonalize $A=\sum a_i x_i^2$ over the ternary field, possible by completing squares in odd characteristic. Write $D=\sum d_i x_i^2+\sum_{j<k} d_{jk}x_jx_k$. Comparing surviving monomials gives

$$
 a_i d_j+a_j d_i=0\quad(i\ne j),\qquad
 a_i d_{jk}=0\quad(i,j,k\text{ distinct}).
$$

* With at least three nonzero $a_i$, every off-diagonal coefficient vanishes. The ratios $d_i/a_i$ on the support are pairwise negatives, hence zero using any three indices. Outside the support the diagonal coefficients vanish too. This contradicts $D\ne0$.
* With one nonzero coefficient, say $a_1$, we have $D=x_1 N$ for a linear $N$. Reduction sends $AD$ to $a_1D$, already available. The new contribution is again $LM$.
* With two nonzero coefficients, both forms involve only $x_1,x_2$ and are independent. Proportionality would violate the first equation since two is nonzero. Thus this can only occur at gate three. For each outside variable $x_k$, the coefficient of $x_k$ times the binary quadratics in the cubic part is $M_k A+L_k D$. Those monomials survive reduction, so independence forces $M_k=L_k=0$. All three quadratic parts now belong to the binary quadratic space. By dimension they fill it, and it has the split basis $x_1^2,x_1x_2,x_2^2$.

Consequently, either each gate adds a split form modulo earlier ones or the result spans the entire binary quadratic space. In both cases split rank three is necessary and sufficient. This proves the same three-gate count for functions. It also gives exact function cost four for the 131 formal cost-four cases at 19 terms. The four formal cost-five cases have function cost between four and five. The extension test alone cannot resolve this last distinction.

## Two products with higher degree

A cubic schedule uses one product inside another.

$$
\begin{aligned}
 g&=d(a+b+d),& h&=(a-b+d)(g-a-b),\\
 H_1&=a+b+c+d+g,& H_2&=c+d+h,\\
 H_3&=c-b+g+h.
\end{aligned}
$$

The term $a^2d$ survives reduction in $h$. This is genuinely cubic. It uses two products at depth two. The zero- and one-gate searches independently prove optimality, since one multiplication can only produce quadratic or affine outputs.

For a schedule that keeps the full sum as the first check, use

$$
\begin{aligned}
 g&=(a-b)(a+b-c),& h&=(g+a+b+d)(g-a-d),\\
 H_1&=a+b+c+d,& H_2&=h+g-a+d,\\
 H_3&=H_2+b.
\end{aligned}
$$

This gives the first check for free and the whole triple for two products. The quartic contribution includes a nonzero $a^2b^2$ term. The census below excludes a cubic with the full sum **at cost two**.

### Exhausting nested products

For the first gate remove constants from both factors. Expanding the difference supplies only free affine corrections. For the second gate, affine corrections may also use the first gate. Thus one may use
$$
 g=L_1L_2,\qquad h=(L_3+\alpha g)(L_4+\beta g),
$$
with homogeneous linear $L_i$. Rescaling a factor simply rescales the gate, absorbed downstream. A zero factor drops a gate. Therefore one needs 820 unordered pairs of projective directions in four variables, then $121\cdot122/2=7,381$ in five variables, including squares. Outputs are linear forms in $(a,b,c,d,g,h)$ up to a nonzero scalar and additive constant. There are at most 364 output directions per configuration. Repeated outputs are allowed. Check the same miss-set conditions as before.

| Gates | Gate configurations | With a compatible pair | With a valid triple |
|---:|---:|---:|---:|
| 0 | 1 | 0 | 0 |
| 1 | 820 | 15 | 0 |
| 2 | 6,052,420 | 340,674 | 234 |

There are 906 successful configuration-and-output records. Of these, 140 have degree three and 766 have degree four, both formally and after interpolation. Exactly 103 use the full sum, all quartic. Each record's degree was independently computed on all 81 inputs. Counts here concern circuit representations. Several representations may realize the same map. The quadratic counts above instead identify output polynomials up to signs, order and constants.

## Reproduction and certificate formats

From the repository root run `sh research/chapter17/circuits/replay.sh`. It needs Python 3.9 or later, NumPy, a C++17 compiler and a POSIX shell. The replay builds in a temporary directory. For the elementary checks, `python3 research/chapter17/circuits/verify.py` alone requires only the standard library. Run with assertions enabled.

| File | What it verifies or records |
|---|---|
| `../protection/projection.tsv`, `../twelve/witnesses.tsv` | Existing Chapter 17 inputs. The verifier checks both Git blob IDs. |
| `verify.py`, `hits.tsv` | All 81 fixed-map comparisons, all prefix distances, the independent zero/one-gate search, and direct replay and interpolation of every two-gate success. Hit strings follow check order. |
| `census.py`, `quadratic-counts.tsv` | Full quadratic search and split-rank histogram by expanded term count. |
| `formal19.tsv`, `optimal19.tsv` | All 154 term minimizers with their formal costs, and the 19 joint minimizers. Each 14-digit vector uses the monomial order given above. Leading zeros matter. |
| `two.cpp`, `winners.tsv` | Complete two-gate enumeration with a byte-for-byte comparison of the seven-column success log. |
| `make_lean.py` | Generate the Lean data and finite proof targets from the pinned inputs. The replay generates a temporary Lean source file. |

The success log stores $i,j,u,v,o_1,o_2,o_3$ without a header. An integer encodes coefficients by its ternary digits, **least significant first**, on $(a,b,c,d,g,h)$. Multiply the forms indexed by $i,j$ to get $g$, then those indexed by $u,v$ to get $h$. Evaluate the three output forms. The cubic example is record `27 31 34 89 121 279 339`. The full-sum example is `7 22 112 137 40 353 356`.

## Lean proof targets and status

The generator emits concrete Lean 4 statements with proposed `by decide` proofs for the finite row count, each schedule’s three prefix tests, the binary norm obstruction, and the fixed map’s coefficient independence. **Lean was unavailable in the execution environment.** Source generation was tested. The Lean file has not been elaborated or kernel-checked. To check it in a Lean 4 environment, run `python3 make_lean.py > Targets.lean` and `lean Targets.lean` in a scratch copy with the same relative input paths. The general lower bounds are mathematical arguments and executable searches, with the following suggested formalization order.

1. **Distance.** Define `validPrefix` and prove `validThree_iff_misses` and `validThree_implies_prefix` by counting deleted hits. Relate the generated natural-number formulas to field evaluation in `ZMod 3`.
2. **Fixed circuit.** Use the vector space of functions on `Fin 4 → ZMod 3` modulo the affine subspace. Prove `gate_span_bound` by induction on a list of product gates. Prove `saturated_gate_span` by dimension equality. For `fixed_cost_ge_four`, restrict the saturated span to the plane, choose the first nonaffine restricted gate and apply `norm_obstruction`. Evaluation of formal programs then transfers the lower bound.
3. **Small search.** Prove `one_gate_normal_form` by expanding affine factors and normalizing the first nonzero coefficient. Prove the finite predicate `no_one_gate_protection` over 820 cases. Combined with `cubic_valid`, this proves the unrestricted minimum without a six-million-case proof.
4. **Quadratic minimum.** Establish `quadratic_enumeration_complete` for all 14 coordinates, and `compatible_iff_pair_cover` for the miss masks. Verify `valid_implies_independent` by a reflected checker for all 13 projective combinations of every surviving triple. This plus `gate_span_bound` and `flipped_valid` yields the quadratic optimum. Proving the aggregate counts alone would omit the independence implication.
5. **Refinements.** Prove `formal_cost_eq_split_cover` by homogeneous truncation, then `three_gate_reduced_iff_split_basis` via the graded-quotient argument above. A separate `two_gate_normal_form` and exhaustive checker would certify the full-sum degree threshold. Verify completeness of the candidate generator before using absence from a success log as a lower bound.
