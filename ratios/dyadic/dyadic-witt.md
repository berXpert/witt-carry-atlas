# Exact dyadic ratios from ternary Witt words

**Computer-assisted proof · December 19, 2026**

For the formal Witt experiment defined below, I obtain this result using the carry lemmas in the two bundled notes.

**Claim.** Every dyadic rational $r\ge1$ occurs as the oriented ratio $e/d$ of a finite ternary word. A dyadic rational is a number $a/2^b$ with integers $a$ and $b\ge0$. The construction allows trailing zeros. In particular every $2(9/8)^j$, $j\ge0$, occurs exactly. The proof does not require a single block acting as multiplication by $9/8$.

This is a derivation with computational checks, pending independent review. The result concerns the ratio of two orders of formal polynomials. It does not assert that every integer is a first response order, or that the ratios are all trapped families. The construction leaves open which values above 4 have a word ending in 1 or 2.

## 1. The requested number

Read interior digits in order of increasing coordinate index. Work over $\mathbb F_3[t]$ with ordinary 3-typical Witt addition. Let $U(w)$ be the final coordinate of $(1,w,0)+[t]$, where $[t]=(t,0,\ldots)$. Define

$$
d(w)=\operatorname{ord}_t U(w),\qquad
e(w)=\operatorname{ord}_t(U(w0)-U(w)),\qquad r(w)=e(w)/d(w).
$$

The outer 1 and 0 are excluded from the word length. Interior trailing zeros specify which coordinate is being measured.

Start with 121 and append these blocks, from left to right.

~~~
F2 E1 F3 F7 F1 F1 F1 F2 E2 E1 F1 F3 F2 E1 F1 F1 F1 00
~~~

The first 201 digits give $n/m=177147/131072$. Appending 00 gives $(d,e)=(m,3n)$, so

$$
(d,e)=27750135411006456549790406814990336\,(131072,531441).
$$

The resulting 203 digits are

~~~
12101010110101101012220110101010110101101010101010101011010110101101011010110101101011010110101011010110101012220110101222011010110101101010101101011010101101011010122201101011010110101101011010110101100
~~~

The final step crosses 4 by a strict comparison. Relative to $m$, the winning order is $3n/m=4.05457305908203125$, and the competing order is at least $2+2n/m=4.7030487060546875$. There is no tie at 4 on this step.

## 2. A real cancellation at four times the parent order

Start at 120110, where $(d,e)=(18,54)$. The three endings are particularly informative. Each entry in the coefficient column refers to the child's zero change.

| Last digit | Child | New $d$ | New $e$ | Coefficient at $t^{72}$ |
|---|---|---:|---:|---:|
| 0 | 1201100 | 18 | 72 | 2 |
| 1 | 1201101 | 36 | 76 | 0 |
| 2 | 1201102 | 36 | 72 | 1 |

Here $72=4\cdot18$. The common row 2 contributes 2 at this degree. The correction for digit 1 contributes 1, giving $2+1=0$ in $\mathbb F_3$. The first survivor is at 76. For digit 2 the correction contributes $-1$. The three coefficients and the later first term can be recomputed by endpoint.py. The child with a cancellation has $r=76/36$, since its $d$ doubled. Appending either unit to the child with ratio 4 gives $(36,72)$.

Thus a cancellation at four times the **parent** order exists. It is distinct from a general rule at current ratio 4. For any current response $x$ and zero change $j$, the next unit responses are $j\mp x^2$. Their possible tie remains at $e=2d$.

## 3. The input lemmas and an endpoint seed

Here are the ingredients used from witt-density.md (sections 4–7) and witt-647.md (the block law and carry proof). Write $m=d,n=e,q=n/m$. The positive residual rows $a_i$ use $P_i(x)=x^{3^i}/3^i$ and
$$
C_i(x)=\frac{(1+x)^{3^{i+1}}-1}{3^{i+1}}
-\frac{(1+x)^{3^i}-1}{3^i}.
$$
With integral lifts, compare rational coefficients modulo the additive subgroup $3\mathbb Z_{(3)}$. Keep fractional terms together until they cancel or lie beyond the cutoff. For $x=U(w)$ the zero change is $a_1-P_1(x)$. On digits 0, 1, 2 the new positive row $i$ is respectively $a_{i+1}+P_i(x)-P_{i+1}(x)$, $a_{i+1}-C_i(x)$, $a_{i+1}+C_i(-x)$.

Use the following row conditions, denoting $L=\min(3m,2n)$.

* Odd row $2s+1$ has order $3^s n$ with unit leading coefficient.
* Even row $2s$ for $s\ge1$ has order at least $3^{s-1} L$.
* For $5/3\le q<2$, also require that rows 2 and 4 agree with $U(w)^3,U(w)^9$ through $3n-2m,4m+3n$ inclusive.

From inputs with $4/3<q<2$ satisfying these conditions, put $M=2^km,\ \tau=8(M-m)+3n,\ \lambda=10M+\tau$, with $k\ge1$. The bundled lemmas give the following operations and restore the conditions.

| Block | Appended digits | Output $(d,e)$ |
|---|---|---|
| $F_k$ | $0(10)^k1101011$ | $(54M,12\tau)$ |
| $E_k$ | $0(10)^k1222011$ | $(54M,6\lambda)$ |
| $G_k$ | $0(10)^k110101$ | $(4\tau,54M)$ |
| $D_k$ | $0(10)^k122201$ | $(2\lambda,54M)$ |

Use $G_k$ only when $4\tau>27M$. The ratios for $G,D$ are 3 divided by the respective ratios for $F,E$.

**Extending the initial input to 121.** The endpoint $q=2$ is needed only at this particular seed. Here the prefix orders before the three digits are 1, 2, 4, and the final pair is $(6,12)$. At row $2s$ for $s\ge1$ the contributions from the initial row and the three digits have respective orders $(12,6,8,8)3^s$. At row $2s+1$ the orders are $(18,12,12,16)3^s$. The two terms at $12\cdot3^s$ each have coefficient $+1$, from the negative odd scalar correction for digit 1 and the positive even correction for digit 2. Their sum is nonzero. These lists follow by shifting the rows and using the leading exponents and signs of section 4 of witt-density.md. This proves the first two row conditions.

In the proof of section 6 of that note the high-range precision requirement serves to evaluate the first $H_1=U(w010110)$. For 121 we can evaluate this small polynomial directly. The integer ghost recurrence in endpoint.py gives
$$
\operatorname{ord} U(121010110)=84=8\cdot6+3\cdot12.
$$
This replaces the first-repetition comparison, including its strict upper endpoint. All other bounds needed at $w0$ follow from the first two row conditions. In particular $x$ has order 6, the zero change has order at least 18, row 2 has order 36, and row 3 has order at least 54. The repeated 10 identities now give $\operatorname{ord}H_k=8(M-6)+36$ by the same later-repetition recurrence, whose error has order at least $16M$ in the preceding scale $M$. The strict bounds $6M<\tau<8M$ hold for every $k\ge1$. The finishing calculations for all four blocks use these bounds and the rows after the repetitions, so they apply unchanged. Their outputs are interior inputs. This argument does not extend the endpoint to arbitrary words of ratio 2.

## 4. Inverting the block functions exactly

**Lemma.** Every dyadic $x$ with $4<x\le6$ has a word satisfying the preceding input conditions with $3q=x$, allowing the endpoint seed for $x=6$.

In the coordinate $x=3q$, the two forward functions on a parent value $y$ are
$$
F_k:\quad x=\frac{16}{3}+\frac{y-8}{3\cdot2^{k-1}},
\qquad E_k:\quad x=6+\frac{y-8}{3\cdot2^k}.
$$
Stop at $x=6$. Otherwise $x$ cannot equal $16/3$, which is not dyadic.

* Below $16/3$ set $\delta=16-3x$.
* Above $16/3$ set $\delta=18-3x$.

Choose the least $h\ge0$ such that $2^h\delta\ge2$. Then $2\le2^h\delta<4$ and $y=8-2^h\delta$ is in $(4,6]$. In the first case use $F_{h+1}$, in the second use $E_h$ (here $h\ge1$).

If $h>0$ and $x$ has a nontrivial power of two in its reduced denominator, that denominator strictly decreases. If $h=0$, then $y-4=3(x-4)$, so this step cannot repeat indefinitely in the bounded interval. The only interior integer 5 goes directly to 6. Thus the inversion terminates. Replay the recovered blocks forward from 121.

Moreover, for any such constructed $q$ strictly between $3/2$ and 2, replacing only the final $F$ by $G$ or $E$ by $D$ constructs $3/q$. The condition on $G$ is exactly $q>3/2$ for the original $F$ output.

## 5. Two short endings

For a certified interior input append 011. I obtain
$$
(d',e')=(3n,6m).
$$
The first two row conditions hold for this new pair. Appending 0111 instead gives $(6m,9n)$.

For details work at $w0$, with response $x$, zero change $j$, and rows $b_i$. Write $O_c$ for terms of degree at least $cm$. The zero shift gives $\operatorname{ord} x=m$, $\operatorname{ord}j\ge L$, $b_{2s}$ of order $3^s n$ for $s\ge1$, and $b_{2s+1}$ of order at least $3^s L$ for $s\ge1$. For $q\ge5/3$, $j$ agrees with $x^3$ through $3n-2m$ by section 5 of witt-density.md.

The next two responses are $V=j-x^2$ and
$$
W=b_2-C_1(x)-P_1(V)-V^2
=b_2+x^5-x^2j-j^2+O_6 .
$$
If $q<5/3$, then $5m,2m+L,2L$ all exceed $3n$. Otherwise the high-range agreement cancels $x^5-x^2j$ through $3n$. Hence $W$ starts at $3n$.

The new positive rows are $c_i=b_{i+2}-C_{i+1}(x)-C_i(V)$. For $i=2s+1$ the three orders are at least $3^{s+1}L$, exactly $6\cdot3^s m$, and exactly $8\cdot3^s m$. The middle contribution wins. For $i=2s,\ s\ge1$, the three orders are $3^{s+1}n,4\cdot3^s m,4\cdot3^s m$. Thus the first two row conditions hold and $e'=6m$ since $9n>6m$.

For one extra 1 we need
$$
c_2=b_4+x^{15}-x^6j^3-j^6+O_{18}.
$$
This time cube the same comparison used for $W$, so $c_2$ has order $9n$. Both scalar expansions are verified in endings.py. The final response $T=c_1-P_1(W)-W^2$ starts at $6m$. Its zero change $c_2-C_1(W)-P_1(T)$ starts at $9n$, earlier than $12n,18m$. This proves both formulas.

## 6. The rule for trailing zeros

Assume the first two row conditions with $1<q\le2$ and $q\ne5/3$. If $q>5/3$, also assume row 2 has order $3m$. Write $e_s=e(w0^s)$. Then $d(w0^s)=m$ and for $s\ge2$
$$
\boxed{e_s=\min(3n,5m)+2(s-2)m.}
$$

Put $x_i=U(w0^i)$ and $B_s=x_{s+1}-x_s$. Iterating the zero shift yields
$$
B_s=a_{s+1}(w)-P_{s+1}(x_0)+
\sum_{j=1}^s\left(P_j(x_{s-j})-P_j(x_{s-j+1})\right).
$$
As long as each earlier $e_i>m$, all $x_i$ have order $m$. Each difference in this sum has order $(3^j-1)m+e_{s-j}$ with unit leading coefficient. In the binomial expansion the linear term in $x_{s-j+1}-x_{s-j}$ cancels the denominator $3^j$, and every higher power is strictly later.

First $e_1\ge L$, with equality when $a_2$ has order $L$. For $s=2$, the row has order $3n$, the $j=1$ contribution has order at least $2m+L$, and the other terms begin beyond $8m$. If $q<5/3$, the row wins strictly. If $q>5/3$, we need $a_2$ of order $3m$ for the $5m$ term to win. This is guaranteed by the high-range agreement for certified interior inputs and directly for the odd-integer seed 1.

For $s=3$, the row has order at least $3L>\min(3n,5m)+2m$. At $s=4$ it has order $9n>9m$. Increasing $s$ by two triples these lower bounds while the proposed orders increase by $4m$. The row therefore remains strictly later. The $j=1$ term gives $e_{s-1}+2m$. For $j\ge2$ with $s-j\ge2$ use $3^j-1>2j$. When $s-j\le1$ use $e_{s-j}>m$ and $3^j\ge2j+3$ for $j\ge2$. The separate $P_{s+1}$ term is later as well. This proves the induction.

The excluded equality $q=5/3$ can genuinely change the answer. For example 11011 gives $(18,30)$ and 1101100 gives $(18,96)$ instead of $(18,90)$.

Two simple seeds suffice for all integers above 2. For 1 the pair is $(2,4)$, row 2 starts at 6, and the leading scalar orders give the first two row conditions. For 12011 the pair $(18,24)$ and row bounds follow by applying section 5 to 12. Thus
$$
r(1\,0^s)=2s+1\quad(s\ge1),\qquad
r(12011\,0^s)=2s\quad(s\ge2).
$$
The first odd value uses $e_1=6$ directly.

## 7. Putting the ranges together

For a dyadic target $r$, all the inputs $x$ requested below are dyadic and in $(4,6]$. Use the inverse lemma in section 4.

* At 1 use 1011. For $1<r<4/3$ take $x=9r/2$, so $q=3r/2$. Replace the final block to get $3/q$, then append 011 to get $2q/3=r$.
* For $4/3<r\le2$ take $x=3r$. The excluded endpoint $4/3$ is not dyadic.
* For $2<r<3$ take $x=2r$. Appending 0111 multiplies $q=x/3$ by $3/2$.
* For $r\ge3$, write $r=s+2h$ with $3\le s<5$ and $h$ a nonnegative integer. At $s=3,4$ use the integer seeds. If $4<s<5$, take $x=s$ and append $h+2$ zeros. If $3<s<4$, take $x=3s/2$, so $q=s/2$. Replace the last block to get $3/q$, append 011 to get $s/3$, then append $h+2$ zeros.

This completes the construction. In particular, the entire $9/8$ sequence is covered by the same algorithm. Word lengths need not increase monotonically.

## 8. Reproduction and limits

Run these commands in the extracted directory with Python 3.10 or later, assertions enabled, SymPy and GNU C++17 with GMP.

~~~sh
python dyadic.py
python dyadic.py 4 5 6 531441/131072
python endpoint.py
python first.py
python bridge.py
python endings.py
python tests.py
g++ -O3 -std=c++17 direct.cpp -lgmpxx -lgmp -o direct
./direct < cases.txt > results.txt
diff -u cases.txt results.txt
~~~

The default constructor writes target.csv and ladder.csv and checks all 3,841 multiples of $1/256$ in $[1,16]$ by the exact order formulas. The ladder covers indices 0 through 30. Import words and large integers as text in spreadsheets. The independent direct test covers 133 short examples, using the expected orders only to choose the cutoff and compare the results. The large target uses the carry lemmas, not a full polynomial expansion. The two earlier notes are included for their proofs. Their unrelated search and plotting programs are outside this bundle.
