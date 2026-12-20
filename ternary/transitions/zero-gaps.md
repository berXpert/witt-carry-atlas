# Zero gaps in ternary Witt addition

The [06.1 and 06.2 results](../../lean/STATUS.md#milestone-062-results) establish the state induction and one-unit trapped map. [06.3](../../lean/STATUS.md#milestone-063-results) verifies the signed openings, three row cutoffs, exact orders and return maps. See also the [two-zero test and counts](../../exploration/gap-counts.md).

## One zero gives the shortest escape

Use the last-coordinate response $U(w)$ of $(1,w,0)+[t]$ over $\mathbb F_3[t]$ with formal $t$. Interior words run from low to high coordinates. Write
$$
 A=U(w),\quad B=U(w0)-U(w),\quad
 d=\operatorname{ord}_t A,\quad e=\operatorname{ord}_t B,\quad r=e/d.
$$
A tie means $e=2d$. A cancellation is the choice raising the next order above $2d$. Here **trapped** means $w$ ends in a nonzero digit and $3/2<r<2$. The end-digit qualification matters, because the nonzero-run transition rule is used. Write $P(w)=(d,e)$ and take $b,c$ to be either of the nonzero digits. In equations $2=-1$ in the field.

For a trapped word the following laws hold.

| Extension of $w$ | Pair of orders |
|---|---|
| $b$ | $(e,3d)$ |
| $bc$ | $(3d,3e)$ |
| $0$ | $(d,3d)$ |
| $0^g b$, $g\ge1$ | $(2d,4d)$ |
| $0^g bc$, $g\ge1$, $b\ne c$ | $(4d,6d)$ |
| $0bb$ | $(3e,6d)$ |
| $0^g bb$, $g\ge2$ | $(5d,6d)$ |

With no zero the ratio alternates between $r$ and $3/r$, both strictly trapped. With any positive gap the first nonzero digit produces a tie, and repeating it cancels. Zeros alone never produce a tie from this starting state. After $2k$ arbitrary nonzero digits, the pair is $3^k(d,e)$, and after $2k+1$ it is $3^k(e,3d)$.

The two cancellation orders cross at $r=5/3$. The longer gap raises the order for $r<5/3$, preserves it for equality, and lowers it for $r>5/3$. These are statements about first degrees. Higher coefficients can still distinguish long gaps.

| Interior | $d$ | $e$ | $r$ | After 011 or 022 | After 0011 or 0022 |
|---|---:|---:|---:|---:|---:|
| 1101 | 10 | 18 | $9/5$ | 54 | 50 |
| 11011 | 18 | 30 | $5/3$ | 90 | 90 |
| 1212011 | 54 | 84 | $14/9$ | 252 | 270 |

## Which starting states create traps?

Here is the rule for the first nonzero digit after a gap starting from a word ending in a nonzero digit. A column entry refers to the new ratio after that digit. Write $\beta$ for the leading coefficient of $B$.

| Starting ratio | After $0b$ | After $0^g b$ for $g\ge2$ |
|---|---|---|
| $r<1$ | $3/2$ | tie, repeat $b$ |
| $1<r<4/3$ | trapped at $3r/2$ | tie, repeat $b$ |
| $r=4/3$ | if $b=\beta$, tie and cancel with $-b$. Otherwise above 2 | tie, repeat $b$ |
| $r>4/3$ | tie, repeat $b$ | tie, repeat $b$ |

At $r=1$ compute $t=d(w0)$. For $t=d$ the first row of the table applies. For $t>d$ the ratio after $0b$ is below $3/2$. If $d<t<3d/2$, every gap of at least two gives a tie after $b$ with cancelling digit $b$. For larger rises use the general recursion below. This leaves no need to assume a universal bound on rises.

To see the table, use the four cases R, C, E, O of cancellation.md. In R at $r\ge3/2$ a zero gives C, which persists under further zeros and gives the repeated-digit tie. For $r<3/2$ a zero gives E with parameter $h=e$ and new first order $t=\operatorname{ord}(A+B)$. When $r\ne1$ this is $\min(d,e)$. In E with $t<h$ a unit gives first order $2t$. Its odd row compares $3h$ to $4t$ with coefficients $\beta$ and $b$ for this first gap. At equality, if $\beta=b$ they sum to $-b$, otherwise the leading term vanishes. In E with $t=h$ the new pair is $(2h,3h)$, and with $t>h$ the new first order is above $2h$ and the odd order is $3h$. At $t\le h$ a second zero gives C.

### Recursion for arbitrary finite gaps

Starting after the first zero, keep the letter C, E or O and its scale $h$ if relevant. At each additional zero update the first order from $A+B$ using the current series. In the table $x$ is the first order **before** the next zero or unit.

| Case | Next zero | Next unit |
|---|---|---|
| C | C | tie with the same digit |
| E, $x\le h$ | C | compare $3h$ and $4x$ as above, using the leading coefficient of $a_2$ in place of $\beta$ |
| E, $x>h$ | O with scale $h$ | below $3/2$ |
| O, $x\le2h$ | C | use the O rule below |
| O, $x>2h$ | E with scale $3h$ | above 2 |

In O, $x<3h/2$ gives a repeated-digit tie, and $x>3h/2$ gives a ratio above 2. At $x=3h/2$ the gap itself is tied. Declining that cancellation gives a new tie with cancelling digit $b$. Taking it gives $(d',6h)$ with $d'>3h$, where $d'$ is computed by $U(vb)=B-bA^2$ for the current word $v$. In all cases ties at the end of the gap itself can be tested by checking whether $B$ has first degree $2x$. These transition rules follow from the leading orders in cancellation.md. This recursion classifies a specified finite gap, without claiming every formal state is reached.

For example, $11$ has $(5,6)$ and $r=6/5$. One zero then 1 gives $1101$ with $r=9/5$, a trap. Two zeros then 1 give $11001$ with $r=2$, a tie. The number of zeros needed depends on whether the gap begins before or after entering the trap.

### Return to a trap after cancellation

For a trapped starting pair, the ratios just after the repeated digit are $2/r$ for a one-zero gap and $6/5$ for a longer gap. Both belong to $(1,4/3)$. Thus one more zero and a nonzero digit $c$ produce
$$
 P(w0bb0c)=(6e,18d),\qquad
 P(w0^g bb0c)=(10d,18d)\quad(g\ge2).
$$
The first transformation reverses the ratio to $3/r$ and applying it twice scales both orders by $108=4\cdot3^3$. The second always returns to $9/5$.

## Proof of the exact orders

Use the rational carry rows $a_j$ of cancellation.md. All comparisons discard coefficients of 3-adic valuation at least 1. We use integral lifts of field series when substituting into the normalized polynomials. Write $P_j(z)=z^{3^j}/3^j$ in this proof. The row update is $a'_j=a_{j+1}-f_{b,j}(A)$, and $B=a_1-P_1(A)$ modulo 3. At a trapped word both row families in R are aligned. In particular $a_2$ has order $3d$ and the leading coefficient of $A$, and $a_3$ has order $3e$ and the leading coefficient of $B$. Reading a unit therefore gives $(e,3d)$ by the correction orders $2d,4d$. Since $3d/e$ is also trapped, the rule iterates.

Set $A_g=U(w0^g)$ and $B_g=A_{g+1}-A_g$. A zero preserves $d$ and gives
$$
 B_1=a_2-P_2(A)+P_1(A)-P_1(A_1).
$$
The last difference starts at $2d+e>3d$ by the binomial expansion, choosing lifts that agree below $e$. Thus $B_1$ starts at $3d$. For $g\ge1$ the state is C. The second positive row at gap 1 is $a_3-f_{0,2}(A)$ of order $3e$. All rows $j\ge3$ then have order at least $9d$ by alignment before the gap and the zero corrections. Hence from gap 2 on all rows $j\ge2$ have order at least $9d$, by shifting and the fact that the zero corrections there start at or above $9d$. Applying the displayed difference formula at each new gap shows $\operatorname{ord}B_g>3d$ for $g\ge2$. This also shows directly why longer gaps cannot by themselves create a tie.

Write $C=A_g$, $J=B_g$, $V=U(w0^g b)=J-bC^2$, and $a_2^{(g)}$ for the current second positive row. The component at $V$ has order $2d$, and the next change has order $4d$ with coefficient $b$. Taking the other unit gives order $4d$. Either choice makes the new change order $6d$ by the tie rule in R.

For the repeated digit the exact expression through degrees strictly below $6d$ is
$$
 U(w0^g bb)
 =a_2^{(g)}-f_{b,1}(C)-P_1(V)-bV^2
 \equiv a_2^{(g)}+C^5+2C^2J .
$$
Indeed $-f_{b,1}(z)$ begins with $bz^4+z^5$ modulo 3 through degree 5. The quartic cancels and $J^2$ starts at or above $6d$. For $g\ge2$ only $C^5$ can contribute at $5d$, proving that case.

For $g=1$ we need the stronger row agreement
$$
 a_2(t)\equiv A(t^3)\quad\text{through degree }3e-2d. \tag{1}
$$
The lemma below proves (1). Since $2d+e>3e-2d$ and $3e>3e-2d$, the formula for $B_1$ gives $J\equiv C^3$ through $3e-2d$ by Frobenius. Hence $C^5+2C^2J$ vanishes through degree $3e$. The term $a_2^{(1)}$ survives there, proving the one-zero formula. This proof also gives its leading coefficient, that of $B$.

### Lemma for the higher row agreement

We use the agreement bounds of cancellation.md with the same normalization. Say the even comparison at $k$ holds to $s$ if $a_{2k+2}(t)$ agrees with $a_{2k}(t^3)$ through actual degree $3^{k+1}s$. The odd version uses $a_{2k+3},a_{2k+1}$. For a trap with pair $(x,y)$ define
$$
 p=y-2x/3,\qquad q=3x-2y/3 .
$$
We prove even agreement at $k=0,1$ to $p$ and odd agreement at $k=0$ to $q$. This implies (1) since $3p=3y-2x$.

On a unit transition from first order $u$, the even correction comparisons at $k=0,1$ hold strictly below normalized $3u$, and the odd comparison at $k=0$ holds strictly below $7u$. For clarity the three finite scalar checks on $f_{b,j+2}(z)-f_{b,j}(z^3)$ have first surviving exponents $9,21,27$ for $j=0,1,2$, respectively. They follow by expanding the binomial coefficients as in scalar.py. Substitution of a lift of order $u$ multiplies the degree bounds by $u$, and replacing its cube by the lift evaluated at $t^3$ is valid by lift invariance. Before corrections, even comparisons at $k$ come from odd comparisons at $k$, and odd comparisons at $k$ come from even comparisons at $k+1$ with the normalized bound multiplied by 3.

Every trap ends with a unit. The preceding possibilities in the four-case induction are as follows.

1. **R preceding a trap.** The predecessor must itself be trapped, by the five-category table. For predecessor pair $(u,v)$ the new pair is $(v,3u)$. Thus $p_{\rm new}=q_{\rm old}$ and $q_{\rm new}=3p_{\rm old}$. The old odd comparison at 0 follows by induction and at 1 holds through $4v/3>q_{\rm old}$ by the general agreement table. The old even comparison at 1 holds to $p_{\rm old}$ by induction. The corrections suffice since $q_{\rm old}<2u$ and $3p_{\rm old}<4u$.
2. **C** always gives a tie and cannot start a trap.
3. **E preceding a trap.** Here $3h/4<u<h$ and the new pair is $(2u,3h)$. Hence $p=3h-4u/3<2h$ and $q=6u-2h<4h$. All the old odd rows vanish through normalized $2h$, and the old even comparison at 1 holds through $4h/3$. After shifting these bounds suffice. Also $2h<3u$ and $4h<7u$.
4. **O preceding a trap.** The only possibility has $u=3h/2$ and new pair $(x,6h)$ with $3h<x<4h$. Thus $p<4h$ and $q<8h$. The special odd agreement of O holds to $4h$ at 0, and the general odd agreement at 1 holds to $16h/3$. The even comparison at 1 holds to $8h/3$ for the following reason. O arose from E by a zero with old first order above $h$. In E the odd comparison at 1 holds to $8h/3$, and the even zero corrections at indices $k=1,2$ both start above normalized $3h$. This gives the required inherited even comparison. Finally $4h<3u$ and $8h<7u$.

This completes the induction, including gaps that followed earlier cancellations.

## Reproducibility and limits

Run in the extracted directory with Python 3 and GNU C++17 and assertions enabled.

~~~sh
python3 scalar.py
python3 check.py
python3 check.py 1101 5
g++ -O3 -std=c++17 gaps.cpp -o gaps
./gaps
~~~

The Python examples use a separate integral ghost recurrence. The depth-12 scan uses the scaled residual rows at cutoff 729 from cancellation.md. Of 797,161 normalized interiors of length 0 through 12, 432,380 end in a nonzero digit and have $2d\le729$. Of those, 21,580 are trapped. The $3d$ checks cover 14,540 trapped starts, and the $3e$ precision checks cover 7,748. The 7,260 trapped starts with $6d\le729$ support both choices of opening digit for each of gaps 1 and 2, giving 29,040 repeated-digit checks. All passed. Of these 7,260 starting words, 228 had $3e<5d$, 2,112 had equality and 4,920 had $3e>5d$. The checks labelled equal and rise in results.txt are auxiliary counts at depth up to 11 only. The scan does not certify unbounded statements. Those rely on the mathematical argument.

