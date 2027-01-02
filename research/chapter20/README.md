# Chapter 20 · Arithmetic futures and product memory

**[When does a failure cost a choice?](tree/forced-futures/README.md)** follows 87 back to the family of 35, separates two signed profiles at degree 36 and tests which disturbances can force a sign long before they become visible. The new [cut theorem](tree/forced-futures/charges.md) gives sufficient conditions for dimension one. The required arithmetic estimates remain open. The conditional strict dimension bound now exceeds **0.99997312232**. [The two-mask law](tree/forced-futures/delay.md) holds for five finite certificates. Its extension to the arithmetic tree is open.

**[From 35 to implicit computation](../chapter21/README.md)** follows a second question about partners. Multiplying modulo 81 and testing digit 1, both 35 and 58 pass with 40 partners. Only 20 partners pass with both. The [transform experiment](transforms/README.md) computes every overlap from 85 scores. Chapter 21 collects the [17 applications and libraries](../chapter21/LIBRARY.md), [proofs](../chapter21/THEOREMS.md) and [checks](../chapter21/CHECKS.md).

**[Signed families and waiting times](tree/signed-entropy/README.md)** give a later conditional strict lower bound above 0.99997312198. The signed construction starts with 4 and 79. The width-six decoder needs 14 or 18 extra labels depending on the place. [Evidence and limitations](tree/signed-entropy/CHECKS.md).

**[What arithmetic lives inside 35?](tree/README.md)** Follow the three meanings of nesting from the [agreement experiment](tree/Agreement.md) to the [slope ring](tree/35-inside-35.md). Try the [interactive lab](tree/35-inside-35.html). [Prescribing zeros at 35](tree/astra-zero-memory/README.md) gives a conditional lower bound $\dim_H S_{35}>0.99996483606$. Dimension one remains open. [Checks](tree/CHECKS.md) distinguish the Lean statements, arithmetic arguments and finite censuses.

[Roadmap](ROADMAP.md) · [Experiments and proofs](notes/Witt-product-memory.md) · [Independent replay](audit.md) · [Gold review](review.md) · [Lean](lean/README.md) · [Checks](CHECKS.md)

**What can a number forget about itself before it meets another number?** At four ternary digits, 35 and 58 give exactly the same scaling answers through ten more digits. Multiplying each by 17 and appending just one digit, 1, distinguishes them. The same experiment with eight fixed partners distinguishes every one of the 81 inputs.

## Start with 35

Write the digits of 35 as 2201, least significant first. Append a digit on the right, keeping every zero. For a word $w$ of length $n$ form the [Chapter 15](../chapter15/README.md) response $A_w=((1,w,0)+[t])_{n+1}$. Its coefficients over the ternary field give one geometry. The orders at $0,-1,1$ give another. Reflection makes the first two equal.

| View of 35 | What one sees |
|---|---|
| Arithmetic | $35=5·7$. Its siblings modulo 27 are 8 and 62. |
| Coefficient distance | Among 243 coefficients, 97 differ from 62 and 99 from 8. Every nonsibling is at least 120 changes away. |
| Local orders | $(10,10,8)$ becomes $(18,18,30)$ on 1. On 11 it becomes $(30,30,24)$. |
| Scaling | The first stop fails and the second triples. Thus the second is a successful stop even though the path is not strict. |
| Future class | 58 shares the same successful words and multipliers through depth ten. The class of 31 and 62 adds 88 successful stops. |
| Product tests | 35 gives 01110001 and 58 gives 01001011 in the ordinary experiment below. |

An extension has label $D/d$ if the profile changes from $(d,d,e)$ to $(D,D,E)$ with $De=dE$. Otherwise it has no label. Write $x\preceq_h y$ if every label of x through h digits is also a label of y on the same word. A missing label imposes no condition. Collapse mutual inclusions to draw the partial order. Each failure of inclusion is permanent. Each surviving inclusion has a horizon unless accompanied by a proof.

[Explore the factor lab](Witt-factor-lab.html) by downloading the standalone HTML and opening it locally. Change the first factor to see the adaptive decision tree. All data are embedded.

## Seeing the difference between futures and interactions

| Test | Scope | Result |
|---|---|---|
| Ten-digit order | 7,174,413 profiles | 54 classes, 64 covers, height 13, width 19 |
| Twelve-digit comparison | 797,161 stops | All 715,043 labels of 4 match 16. Another 32,136 occur only for 16. |
| Product memory | All 81 factors, partner unknown | 81 required states, four trits. Eight fixed pass tests are optimal with partners 2 through 80. Seven adaptive tests suffice and are necessary. |
| Product tensor | Digit 1, scalar pass matrix over $\mathbb F_3$ | Rank 80 for ordinary products and 57 modulo 81. The ordinary positive-factor submatrix is invertible. |
| Gold cells | 42,083 strict histories of length 11 starting with zero | Every cell has a certified return path. The improved strict Hausdorff lower bound is 0.97676810. |

The default product experiment keeps **at least four** digits, retaining all higher product digits. The modular control takes the residue modulo 81. The shortest-word control changes the starting history for small factors. In particular, at shortest width the observed nesting of 7, 5 and 35 lasts through eleven digits. At width four the class of 5 and 7 is incomparable with 35. Even at shortest width, 59 and 61 both double on 1 while 3599 fails. Multiplication does not preserve shared futures in general.

![Pass signatures for all factors using the eight fixed ordinary partners](figures/Witt-81-signatures.png)

The finite four-trit lower bound follows from distinguishable rows. Any summary that answers every partner must distinguish every pair of rows. The [Lean certificate](lean/ProductMemory.lean) proves this lower bound for two concrete byte tables. The [bridge](lean/bridge.py) and the [profile checker](check.py) connect the tables to computations of Witt orders. This last connection is external to Lean.

## Reading the order

Read upward. The blue classes lie below 35 and the green ones above it. At depth ten, $4\prec22\prec16$ and $22\prec5\sim7\prec1$. At depth nine 1 was still equivalent to 5 and 7. On 1221111112, 1 scales by 411 and both factors fail. The second split separates 13 from 26. The [directed comparison table](data/pairs.csv) gives first witnesses, with the source in the first column.

![The four-trit order at depth ten](figures/Witt-order-ten.png)

The [review](review.md) proves a common family for 4 and 16. Starting with zero, concatenate any number of 0, 10 and 20 blocks. At every prefix both multipliers equal two to the number of nonzero digits so far. The role of 22 on arbitrary words remains open.

## From repetitions to tensor geometry

After a two-zero reset the blocks $1(2111)^t1\,00$ can be repeated and mixed. Set $q=3^{v_3(t)}$. Their multiplier $3^{2t-q}(5·3^q-1)$ records the ternary valuation of the repetition count. The first three factors are 42, 378 and 3618. The [prime argument](notes/Witt-primes.md) and [two-count laws](notes/Witt-tensor.md) explain the arithmetic behind this plot.

![Repetition counts and the normalized scaling spectrum](figures/Witt-repetitions.png)

For cuts between complete sign blocks, the coefficient observable and the cancellation predicate have linear ranks $2m$ and $3^m$ for sufficiently long sides. With an arbitrary decoder their required prefix messages are $2m-1$ and $m$ trits respectively. At $m=9$ one substitution can be corrected with 21 or 12 transmitted trits. See [message protection](notes/Witt-inheritance.md) and compare [Chapter 16](../chapter16/README.md) and [Chapter 17](../chapter17/README.md). These are different observables and cuts from the two-factor pass matrix.

![Linear ranks of coefficient and cancellation observables](figures/Witt-rank.png)

## A memory distinction that changes dimension

Strict paths require all four seeds 31, 35, 58 and 62 to have one common scale at every prefix. Checkpoint paths permit one skipped check. The figures below record earlier stages. Color indicates the rules available at that stage. A graph rejection can mean that a proof is missing.

![Earlier strict gold regions after an opening zero](figures/Witt-gold.png)

![Refining the earlier boundary classification](figures/Witt-boundary.png)

The refined graph remembers whether a zero has just been taken from the residual state Z. That distinction certifies the factors 13 then 12 on 1022 then 10220, and 12 then 13 on 1011 then 10110 in this context. The [review and exact bounds](review.md) separate the highest dimension certifiable by the previous graph family from the actual dimension. Strict and checkpoint lower bounds now exceed 0.97676810 and 0.99342328. The full Hausdorff dimensions are unknown.

## Research record

The earlier notes preserve intermediate cutoffs and failed guesses. The latest census supersedes their finite counts. See [checks](CHECKS.md) for which experiments are reproduced here.

1. [Polynomial neighborhoods and the doubling tree](notes/Witt-neighborhoods.md)
2. [Scaling blocks, composition and exceptions](notes/Witt-blocks.md)
3. [Why the four seeds separate at depth eight](notes/Witt-memory.md)
4. [Scaling languages and multiplicative memory](notes/proofs.md)
5. [Gold regions and the dimension argument](notes/Witt-gold.md)
6. [Repetition arithmetic and prime spectrum](notes/Witt-primes.md)
7. [Tensor ranks, two counts and boundary memory](notes/Witt-tensor.md)
8. [Depth-nine inheritance, erasures and returns](notes/Witt-inheritance.md)
9. [Depth-ten order, interactions and refined dimension](notes/Witt-product-memory.md)
