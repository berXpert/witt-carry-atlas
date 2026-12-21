# Two substitutions in the centered ternary word

Astra investigation on integrated revision `4df7abe`. [Proof](proof.md) · [Independent review and a sharper correction](review.md) · [Classifier](classify.py) · [Checks](results.txt)

**Research theorem, pending independent review.** No two substitutions restore the excess. In fact for every $k\ge1$, every $1\le i<j\le 2k$, and all four ordered replacements of those two ones by digits in $\{0,2\}$, the genuine centered discrepancy satisfies

$$
\frac83 q\ \le\ o_s R\ \le\ 6q <9q,\qquad
q=3^k,\qquad R=(B-A^3)(1+s).
$$

Positions start at one in reading order. The final 2 is fixed. Both bounds are sharp even at $k=1$ (words `202` and `022`). The following gives the order **and** the leading coefficient. Residue tests and signs use $\mathbb F_3$ throughout. A pair $(d,c)$ in the tables means $c s^{dq}$, with the factor $q$ understood.

## Classification

Write $u=\lfloor i/2\rfloor$, $v=\lfloor j/2\rfloor$, $l=v-u$, $t=k-v$. The first changed digit stops the incoming carry. Consequently the two *output constants* at the selected positions are $(+1,0),(+1,-1),(0,0),(0,-1)$ respectively for the inputs `00`, `02`, `20`, `22`. This is why the order of replacement matters.

### At most one zero output

* `02` always gives $(6,-1)$.
* For `00` take $h=j$, $e=1+2u-v$, $c=-1$ if $j=2k$ and $+1$ otherwise, and $S=k-v$.
* For `22` take $h=i$, $e=1+u$, $c=-1$ if $j=i+1$ and $+1$ otherwise, and $S=k-u-2[2\mid j]$.

For the latter two lines an odd $h$ gives $(4,-c)$. For even $h$ put $C=e^2(c-S)$. Return $(16/3,C)$ if $C\ne0$, otherwise $(6,-1)$.

### Two zero outputs, input `20`

For even $i$ call $u\not\equiv2\pmod3$ the nonvanishing case, referring to the boundary of $g_i$. In the vanishing case define
$$
\lambda=\begin{cases}
2 & u=2,\\
5/3+3^{(u+1)/3-u}&u\ge5 .
\end{cases}
$$

For **odd $j$**, the sign is always negative. Use the first applicable row.

| Condition | $o(R)/q$ |
|---|---:|
| $i$ odd | $8/3$ |
| $i$ even, $l=0$, nonvanishing | $8/3$ |
| $i$ even, $l=0$, vanishing | $2\lambda$ |
| $i$ even, $l>0$, nonvanishing, $l\not\equiv1\pmod3$ | $32/9$ |
| All other odd $j$ | $4$ |

For **even $j$**, if $i$ is odd, $j>i+1$ and $(j-i-1)/2\equiv1\pmod3$, return $(4,-1)$ immediately. Otherwise use this table. The parameter $m$ is a rational number, with physical scale $m3^v$.

| Condition | $m$ | $r$ | $c$ |
|---|---:|---:|---:|
| Odd $i$, adjacent | $2/3$ | $5$ | $-1$ |
| Odd $i$, separated | $8/9$ | $9/2$ | $-1$ |
| Even $i$, nonvanishing, $\beta=2-l=1$ in the field | $8/9$ | $6$ | $+1$ |
| Same, $\beta=0$ | $8/9$ | $6$ | $-1$ |
| Same, $\beta=-1$ | $8/9$ | $25/4$ | $-1$ |
| Even $i$, $u=2$, $3\nmid l$ | $4/3$ | $6/m$ | $-1$ |
| Even $i$, $u=2$, $3\mid l$ | $38/27$ | $6/m$ | $-1$ |
| Even $i$, vanishing, $u\ge5$ | $2\lambda/3$ | $6/m$ | $-1$ |

1. At $t=0$ return $(4m,-1)$.
2. At $t=1$ with even $i$ and nonvanishing boundary, return $(16/3,-\beta)$ if $\beta\ne0$, otherwise $(50/9,-1)$. This is the exceptional subtraction of $A^3$.
3. For $t\ge1$ with $t\not\equiv1\pmod3$, return $(4m,1-t)$.
4. In the remaining cases write $t=1+3b$. Return $(m F^b(r),c)$, where $F^0$ is the identity and
$$
F(r)=\begin{cases}
r&r<5,\\
137/27&r=5,\\
5+(r-5)/9&r>5 .
\end{cases}
$$

The $r=5$ transition applies to the adjacent odd-even pair. Its first return is strictly above 5. For the last row of the table the answer depends both on the first vanishing boundary and on the number of complete returns after the second zero. The bounds follow directly from the tables (in particular $4m\le152/27$ and the high returns decrease toward $5m$).

## Counterexamples and scope

* Reversing the substitutions can take the largest order to the smallest. At $k=1$ the pair `02` gives 18 and `20` gives 8.
* In the single-change study $B$ and $R$ always have the same initial term. For $(k,i,j)=(4,2,6)$ with `20`, the word `121110112` gives $B$ of order 432 and $R$ of order 450, both negative. At $(3,2,4)$ the orders agree at 144 but the sign changes from positive to negative.
* A rule depending only on position residues modulo three misses the dependence on the number of complete three-step returns. For $(i,j)=(1,2)$ the normalized order is $10/3$ at $k=2$, $274/81$ at $k=5$ and $21906/6561$ at $k=8$.
* The proof uses the fixed final digit. It makes no assertion about arbitrary changes to the terminal digit, a third substitution, or orders at the origin.

## Reproduction

From this directory, use Python 3.10 or later and a C++17 compiler with GMP. On Apple Silicon Homebrew installations add `-I/opt/homebrew/include -L/opt/homebrew/lib` to both compile commands. Keep assertions enabled.

~~~sh
c++ -O3 -std=c++17 ../direct.cpp -lgmp -o /tmp/pair-direct
c++ -O3 -std=c++17 ../../centered_audit.cpp -lgmp -o /tmp/pair-centered
python3 -B audit.py /tmp/pair-direct --targets
python3 -B intermediate.py /tmp/pair-centered
python3 -B correction.py /tmp/pair-centered
~~~

The direct checks use the two pre-existing integer-ghost implementations. Neither uses the predicted orders. The pair search goes through $6q$ inclusive, so any failure of the bound would appear as a missing lead and fail the comparison. The larger cases target the return at 5, its iterates, the vanishing first boundary and all three $\beta$ classes. The intermediate checks use the original unmodified centered driver to verify the degree-27 scalar correction, the weight-48 cancellation and the next return for four prefixes. In the last three log lines each tuple gives the first mismatching shift and the actual minus predicted residue, and `None` means agreement throughout the stated window. The range is finite. The claim for arbitrary lengths rests on the proof.

The next experiment I recommend is three substitutions producing three zero outputs. First determine which adjacent zeros alter the initial data for the last unit run, then test whether the return at 5 still has the same sign.
