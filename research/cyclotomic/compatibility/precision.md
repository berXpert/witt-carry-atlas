# How much of the elliptic unit enters the next norm?

The child norm **modulo cubes** depends only on an initial segment of the normalized elliptic-unit series modulo 3. We give a sufficient cutoff at every level, then the composition and inversion algorithms in [child.py](child.py). The proof concerns the block quotient. The projected parent unit in [recover.py](recover.py) still needs its full coefficient precision.

## An input precision bound

Write $N=3^n$, $n\ge1$, $E=72N^2$ for the child ramification degree, $D=E/2$ and $t$ for its uniformizer. This note uses $N$ for the parent modulus. The code variable `N` denotes the child modulus $3N$. Use the [balanced weights](../hilbert/README.md) and $\sigma=\gamma^N$. The norm class restricts to $V_2/V_1$, where $V_j=\sigma^j V_0$. Compute a bound $m$ as follows.

1. Form the ordered list of breaks
$$
 \big(9^j-1\big)_{j=1}^{n+1},\qquad
 \big(12N(3^j-1)\big)_{j=1}^n .
$$
2. Initialize $m=3E/2+1-12N(3N-1)$. For each break $b$ in **reverse** order put
$$
 m\leftarrow\max(\lceil m/3\rceil,m-2b).
$$

If two real normalized series agree modulo $(3,t^m)$, their block quotients give the same cube class. The initial value is $E+12N+1$ and reversing just the final break already gives a value below $E$ for $N\ge3$. In fact the final break is $12N(N-1)$ and the other term is at most $(E+12N+3)/3$. Hence a coefficient difference divisible by three is always harmless at input.

| Parent | Child | $E$ | Sufficient number of coefficients $m$ |
|---:|---:|---:|---:|
| 3 | 9 | 648 | 365 |
| 9 | 27 | 5832 | 2149 |
| 27 | 81 | 52488 | 14733 |
| 81 | 243 | 472392 | 115013 |

**Proof.** Use uniformizer valuation $v(t)=1$. If $\phi$ has displacement estimate $v((\phi-1)a)\ge v(a)+b$ on integral elements, and $2b<E$, then the product over $1,\phi,\phi^2$ carries a unit $1+a$ of depth at least $m$ to depth at least
$$
 \min(3m,m+2b).
$$
The linear sum is $((\phi-1)^2+3\phi)a$. For the quadratic sum expand both conjugates around $a$. Its depth is at least $\min(2m+E,2m+b)$, sufficient whether $m\le b$ or $m\ge b$. The cubic term has depth at least $3m$. The same bound holds for the centered product using $\phi^{-1},1,\phi$ since translation preserves depth.

Apply this to the **ratio** of the two inputs. Multiplication over the eight tame scalars with the prescribed integer weights preserves the depth lower bound. For each digit of the principal norm-one group use $\phi=\tau^{3^{j-1}}$ with a generator $\tau$ congruent to 1 modulo 3 but not modulo 9. Its difference from 1 as a scalar has valuation $j$ at 3. Thus the displacement of $t$ has depth $9^j$ by formal addition and triplication, giving the first list of breaks by expansion in $t$.

The resulting product is in the small field $D_{n+1}$ of degree $24N$, since it is invariant under the principal norm-one group and conjugation. Here one uses complete products with the **exact balanced weights**. The code can subsequently change representatives by cubes because the claim is about the quotient class. On $D_{n+1}$ the break of $\gamma^{3^{j-1}}$ in its own valuation is $4(3^j-1)$ for $1\le j\le n+1$. Indeed with $\zeta$ of order $9N$, $\zeta+\zeta^{-1}-2$ has valuation 8 and its displacement has valuation $4\cdot3^j+4$, as in the [tower calculation](../inverse/tower.md#two-ramification-calculations). The index into the full child field is $3N$. This gives the second list for the first $N$ cyclic factors. All listed breaks satisfy $2b<E$.

Finally the ratio $\sigma^2 V_0/\sigma V_0$ gains $12N(3N-1)$ in depth from the last displacement. Inverting these inequalities gives the recipe. The output discrepancy has depth strictly above $3E/2$, so it is a cube by the logarithm criterion. For descended classes use injectivity on the anti-invariant part from [13.14](../inverse/calibration.md). The truncated series itself need not satisfy a distribution identity.

## Computing the child

The computation works modulo 9 with terms of degree $<3E/2$, using $t^E=3$ through that cutoff by [13.13](../witt/README.md#coordinates-from-the-actual-local-field). Coefficients at degrees $\ge D$ in the degree-$E$ representative are only significant modulo 3. Keeping extra digits there does not change the result. The script verifies the defining torsion relation at this precision. For child order parameter through 243 the point has order at most 729. Use
$$
 \delta=-254(1+i),\qquad\tau=-287+3i,\qquad\gamma=-2 .
$$
Then $\delta^2=-i$, $\mathrm{Norm}(\tau)=1$ modulo 729. The norm and order checks show that $\delta$ gives the eight residue classes, $\tau$ generates the principal kernel and $\gamma$ the principal norm direction. The scalar substitutions use balanced additions from the six triplicates $t,[3]t,\ldots,[243]t$.

On $\delta^j$ the real inverse weights are $(1,-1,0,-1,-1,1,0,1)$ modulo 3. The real weights on the two principal generators are 1. As $-2\equiv1\bmod3$, the [Robert block](../hilbert/README.md#balanced-weights-and-the-small-field) uses those weights directly, with exponent 2 representing inversion. For the odd quotient the weights have no doubling, so invert $h$ first by reflection. Norm pairing in the $\tau$ direction uses the balanced representatives. In the $\gamma$ direction multiply consecutive blocks and retain the last two separately to compute $V_2V_1^2$ modulo cubes.

### Composition modulo 9

For any substitution $z(t)$ set $g=z^3$. Write a bar for conjugating $i$. In $(\mathbf Z/9)[i]$ we have
$$
 g(t)^3=\overline{g}(t^3).
$$
Indeed $z(t)^3\equiv\overline z(t^3)\bmod3$, and cubing gains one trit. This yields a fast exact formal substitution before reducing by $t^E=3$. Split the real input polynomial by degrees modulo three and evaluate the three parts at $g$. At every subsequent split, if $f(X)=\sum_{j=0}^2 X^j f_j(X^3)$, use
$$
 f(g(t))=\sum_{j=0}^2 g(t)^j\,\overline{f_j(g)}(t^3).
$$
Each child needs only a third of the previous series precision. Small blocks use matrix products of coefficients and powers of $g$. Literal substitution on a test polynomial checks every scalar map at the first lift. The saved smaller norm vectors independently test the result.

### Reading the last digit and the full class

Use the [high cube removal](../inverse/README.md#inverting-the-transfer) on the quotient. The printed ancestors are the coefficients at distances $1,3,\ldots,3^{2n+3}$ from the high cutoff. Their alternating sum is the top digit. The [first-depth theorem](../inverse/tower.md#first-depth-theorem) gives $m_0=3N^2+7N+1$ for the Robert norm. It is the same for the odd quotient since $25-[5]$ acts on an odd leading row by $25-5^{m_0}\not\equiv0\bmod3$. In particular the automorphism preserves the filtration and the leading action is invertible there.

For $m\ge m_0$ the odd transfer pivot is $E/3+m$ with coefficient 1. In the geometric expansion of the transfer polynomial the term at $6m$ and the first shift of $3m$ are even. Every other shifted term has degree at least $\min(15m,18m-8)>D$. Thus the six terms retained in `descend` suffice. The odd projection gives ordinary rows $v$ at $m$ and $-v$ at $2m$ when below cutoff, with $4m$ already out of range. The program verifies the leading bound and requires every upper residual coefficient to disappear. These simplifications use the depth theorem, while the direct upper top digit is read before this inversion.
