# The fifth coordinate jumps to 9e

[Previous comparison](fourth-coordinate.md) · [Symbolic calculation](block_identity.py) · [Word experiment](fifth_coordinate.py) · [Optional GMP helper](fast_suffix.cpp)

The first two comparisons suggested $7e/2,9e/2,11e/2$, with $13e/2$ as a possible larger jump. At the fifth coordinate the observed multiplier is **$18/2$**. Here $e$ is the order of $B$ at the descending word and all discrepancies use the same difference row $(A,B,C,D,E,\ldots)$.

| Word | $e$ | $o(C-A^3)$ | $o(D-B^3)$ | $o(E-C^3)$ | Initial coefficient of $E-C^3$ |
|---|---|---|---|---|---|
| 1022 | 12 | 42 | 54 | 108 | $+1$ |
| 2011 | 12 | 42 | 54 | 108 | $-1$ |
| 101022 | 24 | 84 | 108 | 216 | $+1$ |
| 102011 | 24 | 84 | 108 | 216 | $-1$ |
| 10102011 | 48 | 168 | 216 | 432 | $-1$ |
| 1020102011 | 96 | 336 | 432 | 864 | $-1$ |

At 1022 there is a simple way to see which term wins. The first nonzero term of $C$ is at 39, so $C^3$ begins at 117. The fifth coordinate already starts at 108. The predicted degrees 66 and 78 are both too early. In the sampled words $o(C)>3e$, so the leading term at $9e$ always comes from $E$.

## A conditional derivation

Take $w=zbb$ with $b=\pm1$ and write $(x,j,u,v,L,H,I)$ for the first seven coordinates of the difference row at **the prefix $z$**. Let $o(x)=m>0$. Assume that the orders of the remaining six coordinates are at least $(3,6,9,18,27,54)m$, respectively. The [two-digit calculation](descending.md#derivation-and-precision) gives $B$ with first term $-b x^{6}$ through degree $6m$, hence $e=6m$.

The [fourth-coordinate calculation](fourth-coordinate.md) gives $D\equiv -b x^{18}$ through degree $18m$. At the fifth coordinate the normalized ghost equation reads

$$
E=a_6-f_{b,5}(x)-f_{b,4}(j-bx^2)
-P_1(D)-P_2(C)-P_3(B)-P_4(A).
$$

Here $P_i(t)=t^{3^i}/3^i$ and $a_6$ is the normalized ghost at index 6 of the prefix row. Compute using compatible integral lifts before reducing modulo three. Through weight 54, $a_6$ contributes only $I$. The last three divided powers start above 54, using the lower bounds $15,6,5$ on the weights of $C,B,A$. For $D^3/3$ only the weight-18 term of $D$ matters. In the ordinary cube $C^3$ we need $C$ through weight 18.

The [exact rational expansion for both signs](block_identity.py) gives

$$
\begin{aligned}
C&\equiv L-bj^6-j^3x^6+x^{15} &&\pmod{X^{18m+1}},\\
E&\equiv I-bj^{18}-j^9x^{18}+x^{45}-bx^{54} &&\pmod{X^{54m+1}}.
\end{aligned}
$$

Cubing the first line over $\mathbb F_3$ reproduces the three terms involving $j^{18}$, $j^9x^{18}$ and $x^{45}$. They disappear in the difference, leaving

$$
E-C^3\equiv I-L^3-bx^{54}\pmod{X^{54m+1}}.
$$

The weight bounds alone imply $o(E-C^3)\ge54m=9e$. They exclude **both** proposed degrees. The additional prefix comparison $o(I-L^3)>54m$ gives the initial coefficient $-b$ because $x_m^{54}=1$. Equivalently,

$$
E-C^3\equiv B^9\pmod{X^{9e+1}}.
$$

Under the weight bounds this last congruence is equivalent to the additional prefix comparison. For the order alone, a nonzero coefficient of $I-L^3$ at $54m$ could also leave a nonzero result with the other sign. Establishing the input conditions for every reachable descending word remains open. These calculations have not been formalized in Lean.

## What was tested

| Sample | Words | First coefficient $+1$ | First coefficient $-1$ | Failures |
|---|---|---|---|---|
| [Original selection](descending.md#how-we-selected-and-checked-the-words) | 960 | 482 | 478 | 0 |
| Previously excluded length-ten words with $d>e$ | 80 | 40 | 40 | 0 |
| Combined | 1,040 | 522 | 518 | 0 |

The additional run revisited all 2,624 length-ten paths for which the saved graph capped both labels at 244. Recomputing both orders with adaptive precision identified 80 descents, all with $e=324$. They were disjoint from the first sample. All 1,040 words passed the earlier discrepancy checks, both proposed zero-coefficient checks, the order and sign at $9e$ and the seven prefix-coordinate tests including the comparison $o(I-L^3)>54m$.

## A separate sixth-coordinate observation

[Follow-up on 1,040 words](six-seven.md) gives a conditional derivation and tests the seventh coordinate.

For the 214 words from the original selection with $e\le48$, let $F$ be the next coordinate and $c=o(C)$. The sample satisfied

$$
o(F-D^3)=18e+3c,\qquad [X^{18e+3c}] (F-D^3)=-[X^c]C.
$$

The multiplier now varies. At 101022 and 102011 the same $e=24$ accompanies $c=87$ and $84$, giving 693 and 684 respectively. This observation has no symbolic derivation or Lean proof here. The extra run checks it separately from the fifth-coordinate result.

## Reproduce the checks

The test computes integer ghosts independently at the prefix and at the word. It checks every coefficient through $9e$, including the predicted sign. Only the graph labels and the previous data are used for selection and setting precision. A zero prefix through the cutoff is recorded as a lower bound.

From the repository root, use Python 3.10 or newer with SymPy for the symbolic test. The word test also runs without the accelerator.

~~~sh
python3 exploration/block_identity.py
python3 exploration/fifth_coordinate.py --limit 20
~~~

For the full sample, a C++17 compiler supporting 128-bit integers and the GMP development library speed up the integer convolutions. The helper is checked against the original Python routines on 14 combinations of words and row lengths before each run.

~~~sh
g++ -O3 -std=c++17 exploration/fast_suffix.cpp -lgmp -o /tmp/witt-fast-suffix
python3 exploration/fifth_coordinate.py --fast /tmp/witt-fast-suffix
python3 exploration/fifth_coordinate.py --fast /tmp/witt-fast-suffix --extra
~~~
