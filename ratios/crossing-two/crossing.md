# The ternary Witt hierarchy at the boundary 2

This is a proposed derivation using the earlier carry-row lemmas. All words are interiors read from low to high coordinates. For the response $U(w)$ in the last coordinate of $(1,w,0)+[t]$ over $\mathbb F_3[t]$, let
$$
d=\operatorname{ord}_t U(w),\qquad e=\operatorname{ord}_t(U(w0)-U(w)),\qquad r=e/d.
$$
The boundary and family claims here concern words ending in a nonzero digit. A trapped pair is $\{r,3/r\}$ with $3/2<r<2$. Keep the orientation of $r$ as the word grows.

## Two continuations

Let $A=$ `0101101`, $B=$ `011`, $C=$ `01010110101`. Start at `10211101` with orders $(64,108)$. Repeat the 22 digits $1ABC$. The initial 1 is essential because it switches to the partner $p=3/r$ before reading $ABC$.

| Stage | Ratio | Value when starting at $243/128$ |
|---|---|---|
| Read 1 | $p=3/r$ | $128/81$ |
| Then A | $a=18/(8+3p)$ | $243/172$ |
| Then B | $b=2/a$ | $344/243$ |
| Then C | $18/(8+b)$ | $2187/1144$ |
| Alternatively read 1 in place of C | $3/b$ | $729/344$ |

The full repeat has map $T(r)=162r/(80r+9)$. In orders it gives $(11520e+1296d,23328e)$. Starting from $243/128$, the resulting 52-digit word has derived orders $(30743691264,58773123072)$. The first multiplier $T(27/16)/(27/16)=9/8$ changes with the input. In fact $T(r)/r=9/8$ holds only at $r=27/16$.

The partner evolves linearly,
$$
p_{n+1}=40/27+p_n/18,\qquad
p_n=80/51+(32/153)18^{-n}.
$$
Thus $r_n$ strictly increases to $153/80$ from below. After the first step $p_n$ belongs to $[14/9,8/5]$, which is invariant by the displayed update. The alternative final digit produces $s_n=27/(8+3p_n)$, strictly increasing from $81/40$ to $17/8$. All $s_n$ exceed 2 and remain below $2187/1024$.

### Why this is a hierarchy of accumulation points

Replace the seed with $(10)^k110101$, $k\ge4$. By the earlier 27/16 calculation its partner is $16/9-2/(3\cdot2^k)$. For fixed $n$ the resulting partners after $n$ repeats are
$$
p_{n,k}=80/51+18^{-n}\left(32/153-2/(3\cdot2^k)\right).
$$
They converge strictly to $p_n$ as $k$ grows. For $n=0$ they all exceed $\sqrt 3$ and for $n\ge1$ they are all below it. Hence each level contains infinitely many distinct unordered families. The $r_n$ for $n\ge1$ are distinct larger entries, and the initial pair has larger entry $16/9<r_1$. The pair $\{80/51,153/80\}$ is therefore a limit of distinct accumulation points. This does not establish whether a finite word attains that limiting pair. The same argument using $27/(8+3p_{n,k})$ gives a second level of accumulation for the transient ratios.

## Why exceeding 2 changes the rules

For nonzero $c$ the exact response is $U(wc)=U(w0)-U(w)-cU(w)^2$. At $e>2d$ the square gives the first order for either choice of $c$. From the R row bounds the next change has order $3d$. The subsequent unit takes $(2d,3d)$ to $(3d,6d)$. The ratios therefore go from above 2 to $3/2$ to 2. At 2 the two terms have equal degree and one digit cancels. Choosing it gives a ratio below $3/2$ and declining gives $3/2$. A zero can change this itinerary.

For example, the independent integral ghost calculation gives

| Word | $d$ | $e$ | Ratio |
|---|---:|---:|---:|
| 111 | 6 | 15 | $5/2$ |
| 1111 | 12 | 18 | $3/2$ |
| 11111 | 18 | 36 | $2$ |
| 111111 | 36 | 54 | $3/2$ |
| 111112 | 45 | 54 | $6/5$ |

## Justifying the extended block ranges

The first application of $ABC$ uses ratio-243-128.md, including for the varying seeds. Later applications need new ranges. The following proof uses its notation and the accompanying cancellation, zero-gap and 27/16 notes.

| Block | Input $q=n/m$ with orders $(m,n)$ | Output orders |
|---|---|---|
| A | $14/9\le q\le8/5$ | $(16m+6n,36m)$ |
| B | $4/3<q<3/2$ | $(3n,6m)$ |
| C | $38/27\le q\le64/45$ | $(96m+12n,216m)$ |

The A outputs have ratio between $45/32$ and $27/19$, giving precisely the indicated C input range after B. B is unchanged.

At $Z=w0$ use $x=U(Z)$, $j=U(Z0)-x$, $u=a_2(Z)$, $v=a_3(Z)$ with the earlier rational carry rows. Denote order at least $sm$ by $O_s$. At $Z10$ use $X,J,U_2,U_3$ for the corresponding four series and $h=X-(j-x^2)$. For either input range $u$ has order $3n$ and $a_4(Z)$ has order $9n$. In A the lower bounds on $j,v$ are $3m,9m$. In C they are strictly above $2n,6n$. Thus $a_5(Z)$ has order above $24m$ in both cases, and the higher bounds after 10 used in the previous note still hold. Indeed the inherited rows $a_{i+2}(Z)$ for $i\ge4$ have order at least $2c_i m$ by $q>4/3$ and the R bounds, with $c_{2l}=2\cdot3^l$, $c_{2l+1}=3^{l+1}$.

The script extend.py repeats the polynomial calculation for $H_1=U(Z10\,110)$ with weights in twentieths of $m$ on $(x,j,u,v,h)$. The linear term $a_4(Z)$ in $U_2$ is beyond both indicated cutoffs.

| Case | Lower weights | Result |
|---|---|---|
| A | $(20,60,90,180,80)$ | $H_1=ux^8+O_{13}$ |
| C | $(20,56,84,168,80)$ | $H_1=ux^8+O_{12.3}$ |

In each case $8+3q$ lies strictly below the cutoff. Hence $H_1$ has exact order $8m+3n$. In C we have $U_2-X^6=O_{12.6}$ since $9q\ge 38/3$. At scale $M=2m$ the error in the earlier fixed-offset identity from that difference has degree at least $(6.3+4+6)M>16M$. The two other errors start at $16M$ or higher. Thus $H_2=U(Z1010\,110)$ still has order $24m+3n$. For A the order of $H_1$ is strictly between $12m$ and $16m$. For C the order of $H_2$ is strictly between $27m$ and $32m$. The final-digit calculation of the earlier note applies verbatim, proving the table.

### Exact value on the crossing branch

Take the B input $(m,n)$, $4/3<n/m<3/2$, and use $Z=w0$ as above. Put $V=j-x^2$ and $W=U(Z11)$. After B the second positive row is
$$
a_2(Z11)=a_4(Z)-D_3(x)-D_2(V).
$$
Here $a_4(Z)$ has exact order $9n$. The degree-$12m$ terms of the two corrections cancel and their sum is $O_{13.5}$, checked in extend.py using $\operatorname{ord}j>2n$. Since $9n<13.5m$, this row has order $9n$. By B, $W$ has order $3n$ and the change has order $6m$. On reading 1 the new response has order $6m$ since $6n>6m$. The corrections to the change begin at $12n$ and $18m$, both later than $9n$. The resulting orders are $(6m,9n)$, giving $3/b$. This identity for the crossing depends on the preceding B. An arbitrary ratio below $3/2$ does not by itself imply an exact reciprocal rule.

## A bound for any crossing and the proposed fraction

For every word of length at least two ending in a nonzero digit and giving $r>2$, let $x$ be the first order two positions earlier. Then
$$
3\mid d,\qquad d\le 4x .
$$
Here is the argument by the four carry cases R, C, E and O of cancellation.md. All scale parameters $h$ are integers because they are introduced at an integer row order and may subsequently triple.

* If the last two digits are nonzero, the penultimate ratio must be strictly below $3/2$. Its change order becomes the final first order. From R that low ratio requires cancellation at a tie and the change order is $3x$. From C it is impossible. From E it requires $x>h$ and the change order is $3h$. From O it requires cancellation at $x=3h/2$ and the change order is $6h=4x$.
* If the penultimate digit is a zero, it yields C, E or O. C forces a tie at the final digit. In E, writing $z$ for the order after the zero and $H$ for the new scale, crossing above 2 requires $4z=3H$ and gives $d=2z=3H/2$. Here $H<3x/2$ because E arises from R with odd order below $3x/2$ or from O with $x>2h$ and $H=3h$. In O, crossing above 2 requires $z>3H/2$ and gives $d=3H$ with $H<x$ from the preceding E case.

The fraction $2187/1024$ is reduced, so a crossing at that exact ratio would require $d$ divisible by both 1024 and 3, hence $d\ge3072$. The program bound.cpp computes the first orders of **all 265,720 interiors of lengths 0 to 11**, including initial zeros. The largest is 486. Therefore every crossing at lengths through 13 has $d\le4\cdot486=1944$. Length one yields a tie on either unit. This rules out the proposed ratio through length 13 for words ending in a nonzero digit. Longer words remain open. The bound does not address words ending in zero, which are outside the trapped-family definition.

## Checks and reproduction

The finite search uses the scaled rational rows through degree 900 with scaling $729$ and modulus $2187$, storing rows 0 through 12. Higher rows vanish to this precision by the carry bounds in run-law.md. The first order of each word is required to fall inside the truncation. The file bound.txt gives length, count and maximum. The integer ghost recurrence in direct.cpp separately checks a smaller example with starting partner $14/9$ and the entire branch through the return to 2, both old and new test inputs to C, and the short boundary examples. The 52-digit orders and the infinite formulas are derived symbolically. The polynomial checks verify the indicated expansions. The full arguments have not been verified by a proof assistant or independently reviewed.

Extract the archive and run with Python 3, SymPy, GNU C++17 and GMP. Leave assertions enabled. The older note ratio-243-128.md refers to its own earlier test suite, supplied separately in the archive under prior/.

~~~sh
python3 scalar.py
python3 identities.py
python3 blockcheck.py
python3 extend.py
python3 hierarchy.py
g++ -std=c++17 -O3 direct.cpp -lgmpxx -lgmp -o direct
./direct > new-direct.txt
diff -u direct-results.txt new-direct.txt
g++ -std=c++17 -O3 bound.cpp -o bound
./bound > new-bound.txt
diff -u bound.txt new-bound.txt
~~~
