# C14.125 · What two visible columns determine

Astra Lean · Cycle 12, task 4 · `codex/lean-14-two12` · reviewed base `e6419552126ddee2522d81a361bdd2993674d310`

[Two.lean](Two.lean) proves the [C14.118 criterion](../rank11/README.md#the-completion-criterion) for a four-coordinate alternating block over trits with its last two columns missing. **A rank gain of one or two from observing the bottom rows determines the completion rank. Zero gain allows two different ranks.**

Write $S$ in the form
$$
\begin{pmatrix}A&C\\-C^t&eJ\end{pmatrix},\qquad
J=\begin{pmatrix}0&1\\-1&0\end{pmatrix}.
$$
The observation is the entire map $x\mapsto S(x,0)$. Set $a=\operatorname{rank}A$ and $t=\operatorname{rank}S_{:,1:2}$ for the rank of the first two columns. The formal cases use $A=0$ or $J$. A nonzero leading pair can be normalized by scaling an observed basis vector, independently of $e$.

| Leading block | Condition | $a$ | $t$ | Possible completion ranks | Lean certificates |
|---|---|---:|---:|---|---|
| $J$ | Any $C$ | 2 | 2 | 2, 4 | `leading`, [C14.109](../formal8/README.md) |
| Zero | $C=0$ | 0 | 0 | 0, 2 | `same`, `unseen` |
| Zero | $C$ nonzero singular | 0 | 1 | 2 | `factor`, `dependent` |
| Zero | $C$ invertible | 0 | 2 | 4 | `independent` |

Rank certificates use explicit image sizes for linear maps. A line has three outputs and a [plane](../formal10/README.md) has nine, each with injective parameters and attained values. An injective four-coordinate map has rank four and its restriction to the observed input pair is injective.

For $A=J$, the unseen entry $e=\det C$ gives a plane by the pivot elimination, while $e=\det C+1$ gives injectivity. The same pivot criterion gives injectivity for any $e\ne\det C$. For $A=0$, `factor` checks by kernel reduction that every nonzero singular two-by-two cross block is an outer product of nonzero vectors. For such a product `dependent` constructs plane parameters separately at zero and nonzero $e$.

## Controls

* `determined` uses $A=0$ and cross rows $(1,2),(2,1)$. Every completion has rank two.
* `full` uses $A=0$ and $C=I$. Every completion has rank four.
* `ambiguous` uses $A=J$ and $C=I$. At $e=1,2$ the observed maps agree on every input, while the ranks are two and four respectively. Thus even the complete rectangle cannot always decide rank.

## Arithmetic boundary and replay

The examples are synthetic. To apply the criterion to [mixed supports](../rank10/README.md#which-omissions-work), supply the full support and valid section-based omissions, the tame matrix, invertibility of the forced block, and the first Schur elimination. Supply the permutation putting missing columns last and compatible alternating bases, including rank preservation under row and column scalings of the observed and completed matrices. The arithmetic rank equals the reduced rank plus four only after these comparisons. Relating it to Selmer dimension and rational rank needs C14.71 and the section bounds. Larger blocks, including the observed eight-by-six arithmetic collision, remain outside this Lean proof. The two synthetic completions do not imply realizability with fixed prime labels.

Run from the repository root with Lean 4.30.0 and `Std`.

```sh
sh research/chapter14/formal12/check.sh
```

The replay checks C14.85, C14.109, C14.113, C14.117 and this file with warnings as errors. The eight new axiom reports use only subsets of `propext`, `Classical.choice` and `Quot.sound`. No GP computation, Fourier input or arithmetic search enters this replay.
