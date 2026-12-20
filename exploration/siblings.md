# How 12 and 13 trade places

[Discoveries](../DISCOVERIES.md) · [Formal statements](../lean/STATUS.md#milestone-04b-results) · [Descending pairs](descending.md)

Read each digit string from low to high Witt index. Over $\mathbb F_3[X]$ let $A(w)$ be the final response of $(1,w,0)+[X]$, and $B(w)=A(w0)-A(w)$. Write $d,e$ for their orders at zero. The diagram labels each word by $(d,e)$.

```mermaid
flowchart TD
    R["10 · (2, 6)"] -->|1| P["101 · (4, 8)"]
    R -->|2| Q["102 · (4, 8)"]
    P -->|1 cancels| A["1011 · (12, 12)"]
    P -->|2| B["1012 · (8, 12)"]
    Q -->|1| C["1021 · (8, 12)"]
    Q -->|2 cancels| D["1022 · (13, 12)"]
    A -->|0 raises d| E["10110 · (13, 36)"]
    D -->|0 lowers d| F["10220 · (12, 37)"]
    classDef twelve fill:#d6ecff,stroke:#21618c,color:#102e46
    classDef thirteen fill:#ffe7bb,stroke:#a45f00,color:#533300
    class A,F twelve
    class D,E thirteen
```

Both parents at $(4,8)$ have a finite tie. Their first $B$ coefficients are opposite, so the cancelling digits are opposite. At a finite tie the cancelling sign is the coefficient of $B$ at degree $2d$, since the leading coefficient of $A^2$ is 1. See [unique_cancelling_digit](../lean/WittCarryAtlas/Ternary/Children.lean).

## How long do the two repeated branches agree?

For the common prefix $w$, abbreviate its polynomials by $A,B$. The [sibling identities](../lean/WittCarryAtlas/Ternary/Siblings.lean) give

$$
\begin{aligned}
 A(w1)+A(w2)&=-B,\\
 A(w1)-A(w2)&=A^2,\\
 B(w1)-B(w2)&=A^8-A^4-A^2B^2,\\
 D=A(w11)-A(w22)&=A^8+B^2-A^2B^2.
\end{aligned}
$$

At finite $d>0$ and finite $e$, the mixed term has order $2d+2e>2e$. Each pure power starts with coefficient 1. When the two pure powers tie, $1+1=-1$ in the field, so their sum survives. The Lean theorem **repeated_separation** gives the complete table.

| Condition | First degree of $D$ | Coefficient |
|---|---:|---:|
| $e<4d$ | $2e$ | $+1$ |
| $e=4d$ | $8d$ | $-1$ |
| $e>4d$ | $8d$ | $+1$ |

This is the order of a **difference**. It does not by itself give the two individual orders. For prefix 10 it predicts $\min(16,12)=12$. The [individual witnesses](../lean/WittCarryAtlas/Examples/PairedBranches.lean) show which branch survives there.

## Four degrees to watch

| Degree | First event |
|---:|---|
| 6 | The sum $A(101)+A(102)$ acquires a nonzero coefficient. |
| 10 | Both $A(101)^2-A(102)^2$ and $B(101)+B(102)$ acquire nonzero coefficients. |
| 12 | The repeated children first differ. Only 1011 survives at this degree. |
| 13 | The two children agree again at this coefficient. Both give $-1$. |

The entries below use signed representatives. Digit 2 denotes $-1$, so the last row uses addition.

| Polynomial | 8 | 9 | 10 | 11 | 12 | 13 |
|---|---:|---:|---:|---:|---:|---:|
| $B(101)$ | 1 | −1 | 0 | −1 | −1 | 0 |
| $A(101)^2$ | 1 | −1 | 0 | −1 | 1 | 1 |
| **$A(1011)$** | 0 | 0 | 0 | 0 | **1** | −1 |
| $B(102)$ | −1 | 1 | 1 | −1 | 0 | −1 |
| $A(102)^2$ | 1 | −1 | −1 | 1 | 0 | 0 |
| **$A(1022)$** | 0 | 0 | 0 | 0 | **0** | −1 |

The [branch certificates](../lean/WittCarryAtlas/Examples/BranchCertificates.lean) supply the input coefficients. The degree-13 agreement also follows from the leading square calculation. Through degree 15, $D$ agrees with $B(10)^2$. Its degree-13 coefficient is $2B_6B_7=2(-1)(0)=0$.

## One more zero

Let $y$ be the terminal suffix of the Witt sum and $V$ Verschiebung. The first three coordinates of $y-V(y)$ are $A,B,C$. Subtraction here is Witt subtraction. The [difference-row theorem](../lean/WittCarryAtlas/Ternary/Difference.lean) gives

$$
 A(w0)=A+B,\qquad B(w0)=C-P,\qquad P=AB(A+B).
$$

| Parent | First coefficients of $A,B$ | $d(w0)$ | Order of $P$ | Order of $C$ | First contribution to $B(w0)$ |
|---|---|---:|---:|---:|---|
| 1011 | $+1,-1$ at 12, 12 | 13 | $12+12+13=37$ | 36 | $C$ at 36 |
| 1022 | $-1,+1$ at 13, 12 | 12 | $13+12+12=37$ | 39 | $-P$ at 37 |

For 1011 the degree-12 terms in $A+B$ cancel. A [separate coefficient check](../lean/WittCarryAtlas/Examples/ZeroCertificates.lean) gives $-1$ at degree 13. For 1022 the degree-12 term of $B$ survives. In both rows $P$ uses the same three degrees in a different order. The position of $C$ relative to 37 decides which term comes first.

These [two verified words](../lean/WittCarryAtlas/Examples/ZeroContinuations.lean) exemplify the exchange. A population formula for all words of a given length would require a separate counting argument.
