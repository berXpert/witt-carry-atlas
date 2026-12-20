# Which orders can a Witt carry reach?

*Research note, 19 December 2026. These are derivations and reproducible computer-assisted results. They have not been formalized in Lean or independently peer reviewed. No priority claim is intended.*

## The experiment

Choose a prime $p$ and $x=(x_0,\ldots,x_{n-1})$ over $\mathbb F_p$ with $n\ge2$. Add the Teichmüller vector $[t]=(t,0,\ldots,0)$ by the usual $p$-typical Witt law over $\mathbb F_p[t]$. Define

$$
u_j=(x+[t])_j-x_j,\qquad d(x)=\operatorname{ord}_t u_{n-1}.
$$

The order is the least exponent with a nonzero coefficient, and infinity means silence. The variable stays formal. For example, $t^3-t$ vanishes on every element of $\mathbb F_3$ but has order 1. Evaluating at three field elements would lose precisely the information we need.

The last digit cancels from its own response. If $x_0=0$, all coordinates after the first are unchanged by the ghost identities. Otherwise we can normalize $x_0=1$ by Teichmüller scaling, which rescales $t$ by a unit and all coordinates by the same unit over the prime field. For $j\ge1$ the top term of $u_j$ is $-x_0t^{p^j-1}$ by induction. Indeed the pure $t^{p^j}$ cancels, the first coordinate gives this term, and every intervening index $i$ contributes at degree at most $(p^i-1)p^{j-i}<p^j-1$. Thus all active responses have finite order.

## Findings for three

The complete list of positive orders at most 81 that cannot occur at **any** length is

$$
\begin{gathered}
3,7,9,11,17,19,21,22,23,27,31,34,35,37,41,43,\\
44,46,47,49,51,53,55,57,59,67,71,73,74,77,79,81.
\end{gathered}
$$

Every other positive order through 81 already occurred at length 12. The finite calculation below rules out the 32 listed orders for every length. This does not settle order 243 or the conjecture for all higher powers.

### An exact description of the first families

Take $x_0\ne0$ and read just the $h=n-2$ interior digits. In the table, nonzero means 1 or 2. A block means consecutive positions. Write $z_+=\max(z,0)$.

| Order | Necessary and sufficient condition | Full vector count |
|---:|---|---:|
| 1 | All interior digits zero | $6$ |
| 2 | Exactly one nonzero digit | $12h$ |
| 4 | Exactly two nonzeros, except the order-5 case | $12(h-1)_+^2$ |
| 5 | Exactly two nonzeros, adjacent and equal | $12(h-1)_+$ |
| 6 | Exactly three nonzeros forming one block, with any signs | $48(h-2)_+$ |

For example, interior strings 001100 and 002200 give 5. Strings 001200 and 001010 give 4. A string 001210 gives 6. At length 12 the respective counts for orders 1, 2, 4, 5, 6 are 6, 120, 972, 108, 384. The factor 6 comes from the two nonzero initial digits and three free final digits. For order 5 there are $h-1$ possible starts if $h\ge2$, with two signs. For order 4, subtract these cases from $4\binom h2$ interior strings. For order 6, there are eight possible sign choices per block.

The Python verifier checks both directions of each rule simultaneously against the Witt law. It retains up to three nonzero digits and whether there is a gap between them. A fourth nonzero goes to an overflow symbol. It checks every reachable pair consisting of a carry state and this digit record. No assumption about the rules is used to compute a carry.

### Where the 12 and 13 exchange comes from

Read the parent interior in increasing coordinate order, excluding its first and last coordinates. Remove leading zeros only. Each row gives the complete list of interiors that can produce the indicated exchange. The branching digit is the old final coordinate, which becomes interior when a new coordinate is appended.

| Interior after stripping leading zeros | Parent | Branch 0 | Branch 1 | Branch 2 |
|---|---:|---:|---:|---:|
| 1011 or 2022 | 12 | 13 | 12 | 12 |
| 1022 or 2011 | 13 | 12 | 12 | 12 |

For example, 001011 becomes 1011, so the next order is 13 exactly when the old final coordinate is 0. Appending a zero on the right of the interior changes the question. The record 10110 does not match the rule.

Each parent length at least six has exactly one placement of each listed pattern with the correct number of leading zeros. Both first digits are allowed and the new final digit has three choices. Consequently for every child length $n\ge7$, exactly $2\cdot2\cdot1\cdot3=12$ full vectors move from 12 to 13 and $2\cdot2\cdot3\cdot3=36$ move from 13 to 12. These are counts of child vectors, including their last coordinate.

The second Python check uses cutoff 13, records the first four digits after leading zeros and sends any longer record to a single overflow state. It checks the equivalence in both directions, including the branches. Independently, the full length-12 data have exactly 12 and 36 such transitions.

## Why a finite calculation covers arbitrarily many digits

Fix a degree cutoff $K\ge1$. All polynomial arithmetic below discards degrees higher than $K$. Let $m=\lfloor\log_p K\rfloor$, $S=p^m$, $M=pS$, and $L=2m+1$. Use integer representatives $X_i$ of $x_i$ (zero lifts to zero), and coefficientwise integer lifts $U_i$ of $u_i$ with constant term zero. Put

$$
F_r(b,U)=\frac{(b+U)^{p^r}-b^{p^r}}{p^r}.
$$

For $n\ge1$, after processing $X_0,\ldots,X_{n-1}$, define rows indexed by $j\ge0$,

$$
R_j=S\left(\frac{t^{p^{n+j}}}{p^{n+j}}-
\sum_{i<n} F_{n+j-i}(X_i,U_i)\right)\pmod M.
$$

Here $n$ is the number of processed digits, so the next response is $u_n$. Use the rows for $0\le j<L$ as the state.

**Why the scaling works.** In the coefficient of $U^k$ the normalized binomial coefficient is $\binom{p^r-1}{k-1}/k$. Its denominator has at most $m$ factors of $p$ for $k\le K$. In fact $S\binom{p^r}{k}/p^r$ is an integer. The same scaling clears every surviving pure power.

**Reading the order.** The ghost equations for Witt addition give $R_0/S\bmod p=u_n$. To see why the stated lifts suffice, first use the actual integral Witt addition polynomials as lifts. The equation is exact before reduction. Changing any lift by a multiple of $p$ changes its $p^r$-th power by a multiple of $p^{r+1}$ by repeated application of the binomial theorem. The scaled equation therefore survives reduction modulo $M$. In particular every coefficient of the representative of $R_0$ is divisible by $S$.

**The tail is constant.** For $r\ge L$ and $1\le k\le K$, use

$$
\frac{1}{p^r}\binom{p^r}{k}
=\frac{(-1)^{k-1}}{k}\prod_{a=1}^{k-1}(1-p^r/a).
$$

Each product factor is 1 modulo $p^{m+1}$ in the $p$-adic sense since $v_p(a)\le m$. Multiplication by $S/k$ preserves this precision. Also $b^{p^r-k}$ is constant modulo $M$ as $r$ increases beyond this threshold for a unit $b$, by Fermat's theorem followed by repeated powering. For $b=0$ the relevant terms vanish. The pure power $t^{p^r}$ is past the cutoff. Thus $R_{L-1}=R_L=\cdots$ because the youngest processed index has exponent parameter $j+1$. This argument also holds when $m=0$.

**One transition.** Take $U$ to be the coefficientwise representative of $R_0/S$ modulo $p$. For the next digit $b$, set

$$
R'_j=R_{\min(j+1,L-1)}-S F_{j+1}(b,U)\pmod M.
$$

Start with $x_0=1$, $U_0=t$ in the row definition. Closing the reachable set under every digit proves the result for all finite words by induction on word length. A zero first row means only that the current order exceeds $K$. A future response might come back into range, so the verifier continues exploring these states. Identical states need to be processed only once.

## A general consequence for counts

**For any fixed prime and any fixed finite order, the population is eventually a polynomial in the vector length.** The starting length may depend on the order and the prime.

Here is a proof. Suppose every row has order at least $w$ modulo $M$. Through degree $2w-1$ a transition is just a shift with the last row repeated, followed by subtracting the same row from every entry if the digit is nonzero. Indeed all terms of degree at least two in $U$ disappear in that range, and the linear coefficient $b^{p^{j+1}-1}$ is 1 modulo $p$ for a unit. In particular the lower bound $w$ persists. After $L-1$ shifts all rows agree through degree $2w-1$, since subtracting a common row has no effect on differences. The next nonzero digit then kills these coefficients in every row. Therefore within any block containing $L$ nonzero digits the minimum order at least doubles, up to the cutoff. Starting at $w=1$, sufficiently many nonzero digits force the zero state. The number of nonzero digits in a word yielding a fixed order at most $K$ is consequently bounded independently of its length.

Next, a run of zeros eventually fixes the entire state. In degree one the update is just a shift with the last row repeated. In degree $a>1$, the correction for digit zero comes from $U^{p^{j+1}}$ and depends only on degrees below $a$. Once those have stabilized the correction is constant in time. It is zero at the final row because $p^L>K$. Thus each degree stabilizes after at most another $L$ zero steps. We may cap all zero-run lengths at $KL$ without changing the final state.

There are now finitely many patterns of nonzero digits with capped gaps, including the two end gaps. If $s>0$ of the gaps are at the cap, exactly $E$ additional zeros can be distributed among them in $\binom{E+s-1}{s-1}$ ways. Here $E$ is the desired word length minus the capped length. For sufficiently long words the patterns with no capped gaps contribute nothing. The remaining finite sum is polynomial in the word length. The free endpoints multiply this by $p(p-1)$. This result concerns one fixed order at a time. It does not imply a limit for the overall retention percentage.

## Reproduction and scope

Run from the directory containing the two source files. Keep assertions enabled.

```sh
python3 witt-patterns.py
g++ -O3 -std=c++17 witt-check.cpp -o check27
./check27
g++ -O3 -std=c++17 -DEXPONENT=4 witt-check.cpp -o check81
./check81
```

| Test | Reachable states or pairs | Digit transitions |
|---|---:|---:|
| Rules through 6, both initial signs | 165 | 495 |
| Exchange rule through 13, both initial signs | 756 | 2,268 |
| Orders through 27, normalized | 8,067 | 24,201 |
| Orders through 81, normalized | 5,525,507 | 16,576,521 |

The C++ program uses exact equality of row encodings, including after a hash collision. It uses Pascal's rule for the binomial coefficients and processes the digits $0,1,-1$. The 81 run needs several GB of memory. The Python program uses direct binomial coefficients. A separate Python and NumPy traversal with one extra tail row also found 5,525,507 states and the same 32 gaps. The earlier direct length-12 data matched every digit and exchange rule. The calculation is finite and reproducible, but the implementations remain part of what a reviewer should check.

## Reading and attribution

* [Roquette, History of Valuation Theory, section 4.3.3](https://www.mathi.uni-heidelberg.de/~roquette/hist_val.pdf) covers the 1930s origins.
* [Xu, Dai and Dai, 2010](https://arxiv.org/abs/1007.0878) compute operations for Witt vectors over the two small prime fields.
* [Finotti, Computations with Witt Vectors and the Greenberg Transform](https://luisfinotti.org/math/papers/witt.pdf) treats symbolic computations with Witt vectors.
* [Buium, Differential Calculus with Integers](https://math.unm.edu/~buium/resdes1.pdf) and [Pasten, Arithmetic derivatives through geometry of numbers](https://arxiv.org/abs/2106.16165) give distinct perspectives on arithmetic differentiation.
* [The abc repository overview](https://github.com/lsernau/abc-lean#overview) motivated the question. Its global height argument is separate from this formal local experiment.

These references supply context. The finite-state calculation and population argument above were derived for this experiment. The literature search did not establish priority.
