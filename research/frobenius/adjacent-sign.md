# The adjacent 20 branch reverses the ninth-power sign

[Pair classification](astra/two-perturbations/README.md) · [Astra's proof](astra/two-perturbations/proof.md) · [Checker](adjacent_sign.py) · [Results](adjacent-results.txt)

**Research proof conditional on Astra's pair comparisons (3)–(5).** This refinement is for the first two positions only. It needs independent review and has no Lean verification.

## Review of the published branch

I reviewed [d5a03db](https://github.com/berXpert/witt-carry-atlas/commit/d5a03db4d2ec18010b58149adc5b1414efc8e5ea), based on 4df7abe. I found no contradiction in the pair classification. I checked the ordering of input changes versus output constants, the terminal subtraction, the old term in the three-step lemma and the signed return. The unaltered-family [6q comparison](astra/two-perturbations/review.md) is the restriction of [the 15q comparison](nonlinear.md) to a smaller window. The next summand starts at $6q+3E$.

Two points matter for the pair proof.

* After the first changed digit the carry has stopped. Thus only the ordered input changes 2 then 0 give two zero output constants. At the terminal step omit the final split for $B$ and treat the field cube separately. The word 121110112 gives orders 144, 432 and 450 for $A,B,B-A^3$ respectively.
* At the adjacent entrance $P$ starts negative, $X=-P^6+P^8+O(9M)$ and $W=P^{15}+O(19M)$. Thus $W^3+X^5W=5P^{47}+O(48M)$. It would be incorrect to assert that the whole intermediate difference starts at weight 47. The earlier term $-X^3 P^{27}$ has weight 45. Its two images under $z\mapsto z^3+X^{15}z$ cancel below weight 144. The cross term $X^3W^2$ at weight 48 cannot affect 137. The surviving $5X^{15}P^{47}$ has weight $90+47=137$ and sign negative. The new scale is $27M$.

I reran the published audit through $k=7$ (112 singles, 1,008 pairs), the four intermediate probes, the nonlinear comparison and the arithmetic range and parity checks for 173,840 pairs through $k=40$. The nonlinear check reused independent raw centered data for $k=11$. I did not rerun the entire eight-case large target list. The first-position family at $k=8,11$ was recalculated below with a different driver.

## A signed digit formula

Write $b\ge0$, $k=2+3b$, $M=2\cdot27^b$. Change the first two ones of $1^{2k}2$ to 20, giving $w_b=20\,1^{2+6b}2$. Work over $\mathbb F_3$ with $s=t-1$. Write $O(d)$ for terms of degree at least $d$ and put

$$
V_b=s^{-15M}(B-A^3)_{w_b}(1+s).
$$

Define the polynomial $K_b$ using the ternary digits $d_i$ of $b+1$:

$$
\sum_r c_r z^r=(1-z)^{b+1}=\prod_i(1-z^{3^i})^{d_i},
\qquad K_b=\sum_r c_r\,s^{3M(1-3^{-r})}.
$$

The output below $9M$ needs only $V_b$ below $3M$ and these digits.

$$
\boxed{V_{b+1}=K_b^6 V_b^3+V_b^9+V_b^{27}+O(9M).}
$$

In particular the unweighted rule through the strict $6M$ window has **positive** ninth power. This reverses the sign of the [original all-ones law](two-rates.md).

### Derivation

Use the notation of [Sections 3–5](astra/two-perturbations/proof.md#3-propagating-pairs-through-positive-units) with $i=1,j=2,h=3b$. Write $U=U_h$, $Z=Z_h$, $X=U_{h+1}$, $D=U_{h+2}$ and $W=Z_{h+1}+X^2$. These letters are local to Astra's proof. They are separate from the unperturbed discrepancy. Here the old scale is $M$, and a subscript “next” advances by three pair steps. We have $o(Z)\ge5M$, $o(X)=6M$, and $W=Z^3+O(18M)$ by (3). Let $\chi_b=-X/s^{6M}$.

The readout calculation in Section 5 gives $V_b=(Z/s^{5M})^3+O(3M)$. Indeed the final square is omitted, the divided cubes cancel to the stated precision, and $A^3$ starts at $18M$. This comparison holds even for the seed where $Z$ starts at exactly $5M$.

In (4) discard $X^3W^2$ only after accounting for its weight 48. The image of the earlier $P^{27}$ term is negligible as above. Applying (5) and keeping weights below 138 gives

$$
\begin{aligned}
Z_{\rm next}
 &= (W^3+X^5W)^3 + X^{15}(W^3+X^5W)+O(138M)\\
 &=W^9-X^{15}W^3+X^{20}W+O(138M).
\end{aligned}
$$

The two middle contributions sum to $2=-1$. Since $X$ starts **negative**, the odd exponent 15 reverses that sign once more. Put $z_b=Z/s^{5M}$. Division by $s^{135M}$ gives

$$
z_{b+1}=z_b^{27}+\chi_b^{15}z_b^9+\chi_b^{20}z_b^3+O(3M).
$$

### Why the unit comes from the digits

The ordinary first readout on $w_b$ with the terminal 2 replaced by 1 is $X$. The small centered computation on 20111 gives $\chi_0=1-s^4+O(6)$. For the iteration, (3) and (4) give $D=X^3+O(27M)$ and $Z_{h+2}-D^2=O(45M)$. Consequently $U_{h+3}=D^3+O(81M)=X^9+O(81M)$. The next first row then gives

$$
X_{\rm next}=X^{27}+X^{36}+O(243M),
\qquad
\chi_{b+1}=\chi_b^{27}-s^{54M}\chi_b^{36}+O(81M).
$$

Inductively $\chi_b=1+O(2M)$. In the shifted term replace $\chi_b^{36}$ by $\chi_b^9$ to this precision. The relative exponents $1-3^{-r}$ in units of $3M$ are preserved by the first term and advanced to $1-3^{-(r+1)}$ by the second. The minus sign multiplies the coefficient list by $1-z$ at each step. Thus $\chi_b=K_b+O(3M)$.

Now $\chi_b^{15}=1+O(6M)$. Cube the formula for $z_{b+1}$ and apply the two readout comparisons. Since $\chi_b^{60}=\chi_b^6+O(9M)$ and $\chi_b^6=K_b^6+O(9M)$, this proves the displayed digit formula.

## The seed explains the exceptional return

The direct seed 20112 gives $V_0=-1+O(6)$. In the first step the three constants cancel. The coefficient $K_0^6=(1-s^4)^6=1+s^{12}+O(18)$ leaves

$$
V_1=-s^{12}+O(18).
$$

Hence $o(R_1)=15\cdot54+12=822$ and the normalized auxiliary weight is $822/(3\cdot54)=137/27$. From then on the cube leads strictly and the excess triples. This yields the complete adjacent first-position sequence for $b\ge1$,

$$
\boxed{o(R_b)=30\cdot27^b+4\cdot3^b,\qquad \operatorname{lc}(R_b)=-1.}
$$

At $b=0$ the order is 30. This recurrence requires fresh input precision for successive full windows. It does propagate the initial term indefinitely.

### Sharp test and operator interpretation

For $b\ge1$ let $n=3^{v_3(b+1)}$ and $e=4\cdot3^b$. The first error of the unweighted positive rule occurs at

$$
9M-\frac{9M}{3^n}+3e,\qquad
\text{sign }-(b+1)/n\pmod 3.
$$

The division precedes reduction. Indeed the first change in $K_b$ is at index $n$ with coefficient $-(b+1)/n$ by the digit product. Taking the sixth power cubes and doubles that coefficient. The leading sign of $V_b^3$ is negative. The shift is inside $9M$ since $n\le b+1\le 2b$.

Rescale by the excess for $b\ge1$ and write $F(f)=f^3$. The operator becomes $1+F+F^2=(1-F)^2$, while the original one is $(1+F)^2$. Over $\mathbb F_9$ multiplication by an element $\iota$ with $\iota^2=-1$ intertwines the two additive operators because $F(\iota f)=-\iota F(f)$. This gives an exact conjugacy of the linear operators after extending scalars. It does not identify the full nonlinear word families.

## Checks and a separate pilot

| Input to output | Minus-sign errors below $6M$ | First plain plus error | Digit-weighted comparison |
|---|---:|---:|---:|
| 0 to 1 | seed | 12 (−) | 18 shifts matched |
| 1 to 2 | 3 | 360 (+) | 486 shifts matched |
| 2 to 3 | 68 | 12,744 (−) | 13,122 shifts matched |

At shift 108 for the middle row, the cube and ninth power each contribute $-1$, giving $+1$. Changing the sign gives zero. All 13,626 shifts agreed with the digit-weighted law.

For three zero **output constants**, the ordered replacements must be 200. A pilot checked all 420 such words at $2\le k\le6$. The smallest and largest observed orders divided by $q$ were $4/3$ and $50/9$. Changing positions 4, 6 and 10 among twelve ones gives 1112101110112 with orders $(1296,3888,4050)$ for $(A,B,R)$. The last two show another cube cancellation. These extrema are observations only. A useful next test is to compare adjacent and separated runs before the third zero and record both signs at the new weight-five entrance.

From the repository root, with assertions enabled, run

~~~sh
g++ -O3 -std=c++17 -fopenmp research/frobenius/centered_audit.cpp -lgmp -o /tmp/centered
g++ -O3 -std=c++17 research/frobenius/astra/direct.cpp -lgmp -o /tmp/pairs
OMP_NUM_THREADS=5 python3 research/frobenius/adjacent_sign.py /tmp/centered --pilot /tmp/pairs
~~~

Omit the OpenMP flag for serial mode. The [log](adjacent-results.txt) includes the separate measured unit checks. The prediction uses only input digits and discrepancy coefficients.
