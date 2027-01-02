# What arithmetic lives inside 35?

**[Forced choices and signed profiles](forced-futures/README.md)** traces the later repairs of the 624 omissions. [Latest evidence](forced-futures/CHECKS.md) separates direct two-place calculations from returns inferred by local lemmas.

**[Follow the coefficient from 4 to 79](signed-entropy/README.md)** and compare two weighted waiting times inside 35. The new graph leaves 624 universal omissions at length 20. The earlier checkpoints below retain their original scope.

[Chapter 20](../README.md) · [Formal scope](lean/README.md) · [Reproduction](CHECKS.md) · [Research queue](../ROADMAP.md)

Write 35 as $1022_3$. What would it mean to put another 35 inside it? The answer depends on what we keep from the first copy.

| Operation | Two copies | What survives indefinitely? |
|---|---|---|
| Keep the four low trits, then write four more | $35+81·35=2870$ | The addresses converge to $-7/16$ in the 3-adics. |
| Substitute the slope series into itself | $35^2=1225$, seen as 10 modulo 81 | The powers fill the residues $\pm1$ modulo 9 at every width at least two. |
| Repeat the actual 325-digit address word | Just before the last digit of the second copy, the slope has order 10 | Every stop succeeds, even though 10 cannot be the order of a nonzero arithmetic address slope. |

Try [35 inside 35](35-inside-35.html) offline. Compare the three orbits, then select zero on the repetition map. The other labs show [the tree](Tree-inside-35.html), [all 22 primes below 81](Prime-map.html) and [the 243 seeds](Universe-243.html). Download the HTML files to run them locally. GitHub's source viewer displays code.

## Reconstructing the ring

Digits in an extension are read **low first**. For seed 35 the order pair starts at $(10,8)$. An endpoint succeeds when $4D=5E$. A strict history requires this at every prefix. After 000 and the sign 1, the loops $B=2112$ and $C=2211$ each scale the first order by nine. For $N=3^m$ the word $H_N(a)=1C^{N-a}B^a$ places the address $0\le a<N$ at a common length after 000. The represented object is a ratio of two polynomials over the ternary field. Different histories can have the same ratio.

The [tree argument](Tree-inside-35.md) gives the distinguishing order $\operatorname{ord}_z(R_a-R_b)=3^{v_3(a-b)}$ for distinct addresses. With $K(U)=(1+U)/(1-U)$, the identity $K(R_a(z))=K(z)^a$ gives two operations:

$$
R_{a+b}=\frac{R_a+R_b}{1+R_aR_b},\qquad R_{ab}=R_a\circ R_b.
$$

Indeed applying $K$ to the composition gives $(K(z)^b)^a$. The input series have zero constant term, so substitution respects truncation. The distinguishing order gives exactly the residue classes modulo $3^m$ at precision $z^{3^m}$. Taking compatible truncations gives a copy of $\mathbb Z_3$. This identifies a ring of **represented slopes**. It does not recover a canonical product from an unlabeled distance tree, or turn a fixed sign-pair suffix into a general multiplier.

For example $R_5\circ R_7=R_{35}$. Six successive multiplications by 35 act modulo 81 as multiplication by $28=1+27$. That cycles $35\to8\to62\to35$. In a separate construction the same three addresses can be switched freely as words, even at varying widths with $a\equiv8\pmod{27}$. The proof uses 27-copy loop congruences and the intermediate phases of a finite orbit. The shared period alone would not prove switching.

## Which observations need more memory?

* **Repetition.** All 81 literal repetitions survive. At address 35 a reduced column returns after 81 double periods modulo $z^{11}$. Zero alone at this width needs unbounded coefficient depth for this test. At the first digit of copy $6n+2$, $n\ge1$, its index is $81+3^{v_3(n)}$. The first exact cancellation uses a separate conservation argument. This is a statement about observation depth, not minimum algorithmic storage.
* **Residual and programmed memory.** After normalization at either place, the limiting residual ratio and a programmed reading both have order $2·3^i$. Their difference has order $3^{i+1}$ for $i\ge1$. Thus at generation three they start at 54 and first disagree at 81. The [derivation](35-inside-35.md) uses convergence and the [conserved excess](Conservation-54.md).
* **A detector at 737.** A polynomial in two responses has orders $(73,64)$. No ordinary suffix can attain that pair. The argument uses a cutoff and 9,459 reduced cases. Independently, all 2,391,484 actual continuations through length 13 pass. Higher-order disagreement remains possible.
* **Entropy.** The [earlier 189,328-state graph](Invisible-histories.md) gave a strict lower bound above 0.9807502030924. The [new return argument](astra-zero-memory/README.md) gives $\dim_H S_{35}>0.99996483606$ assuming its local lemmas. Keeping every assignment for each permitted mask gives $>0.99604986777$. The three freely switched words alone have dimension $1/325$. Dimension one remains open.

The [complete argument](35-inside-35.md), [Astra review](astra-review.md), [entropy review](gold-review.md) and [Lean scope](lean/README.md) separate research proofs, checked calculations and formal statements.

## Reading the experiments in order

The following are historical research notes. Their references to scripts and bundles describe the original experiments. [Checks](CHECKS.md) lists the subset reproduced here. Later cutoffs above supersede earlier horizons. Earlier prerequisites include the [local estimates](../notes/Witt-neighborhoods.md), [sign recurrences](../notes/Witt-tensor.md) and [graph review](../review.md).

1. [Agreement](Agreement.md) compares the successful stops of 35 with the intersection for 730 and 947. The [new census](CHECKS.md) extends this identity through eleven digits and checks both representations of 22. [Genealogy](Genealogy.md) traces the 96 first failures and the roles of 5 and 7.
2. [Minimum](Minimum.md) investigates cancellation and the obstruction at $34=2·17$. [Beyond 35](Beyond-35.md) separates dimension, measure and a whole surviving cylinder.
3. [Arithmetic encoding](Encoding-35.md) gives a block code. [Conservation](Conservation.md) explains the persistent difference $(6,8)$ in the moving tests for 34.
4. [Prime stories](Prime-stories.md) and [Zero and 89](Zero-and-89.md) compare the arithmetic square and the family of 11. [Prime data](Primes.csv) and [five-trit data](Seeds-243.csv) preserve the two widths.
5. [Eight and zero](Eight-and-zero.md), [invisible histories](Invisible-histories.md) and [the excess 54](Conservation-54.md) lead to [the arithmetic tree](Tree-inside-35.md) and [its ring operations](35-inside-35.md).
