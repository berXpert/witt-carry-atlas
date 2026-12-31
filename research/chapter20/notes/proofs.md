# Two scaling languages and a limit on multiplicative memory

[Chapter 20](../README.md) · [Current checks and coverage](../CHECKS.md) · Historical research note

Research argument · 30 December 2026. These arguments have not been formally checked in Lean. The preceding notes Witt-memory.md, Witt-blocks.md and Witt-neighborhoods.md in the earlier study give the seed, scalar and residual lemmas. The new calculations use the [Atlas residual update](https://github.com/berXpert/witt-carry-atlas/blob/main/exploration/residuals.md) and adapt the idea of the [ratio repetition law](https://github.com/berXpert/witt-carry-atlas/blob/main/ratios/rational/rational-witt.md) to simultaneous local orders.

## 1. What is being measured?

An infinite continuation has ternary digits in low-first order. The distance is $3^{-n}$ for a common prefix of length $n$ followed by a mismatch. At a finite stop, compare the orders at $0,-1,1$ with the corresponding seed profile. A positive common scalar is a success. A split means 31 and 62 scale by a common factor while 35 and 58 fail to scale uniformly. The following subsets are defined by **when** success or a split must hold.

* At every digit, all four succeed with the same factor. The counterpart has a split from the end of the chosen witness onward at every digit.
* At checkpoints, all four succeed with the same factor, or respectively exhibit a split, with at most two digits between consecutive checks after the initial prefix.

The larger sets allowing merely infinitely many successes or splits contain the respective checkpoint sets. These are address dimensions, with no claim of equivalence to the finite coefficient Hamming metric.

## 2. States and leading terms

At a single place let $r$ be the residual vector, $A=r_0$, $d=v(A)>0$ and $q=3^h$. A digit $b$ updates the vector to $Sr+D_b(A)$ by Witt addition. Write 2 as −1. At zero digit $D_0(A)=[A]$. For signs the leading terms at indices $2h,2h+1$ are $-bA^{2q},bA^{4q}$. For the odd coefficient, use the coefficient product in the preceding scalar proof at $j=2h+1,k=4q$. The only factor contributing at valuation $h$ in the product difference is at $i=3q$, giving $-3^h$ modulo $3^{h+1}$. Multiplying by $-b/k$ gives $b/4=b$ in the field. The prior coordinate powers have strictly higher reduced order by the lifting argument of that proof.

All bounds below are local. If the lower bounds at adjacent indices grow by a factor strictly less than 3, the Witt carry from earlier positions has strictly higher order, by weighted homogeneity. Non-strict growth suffices for lower bounds. Write $P\sim Q$ here to mean equality of leading terms.

* Z requires orders at indices $2h+1,2h+2$ at least $3dq, (9/2)dq$.
* $T_β$, for $β$ in the ternary field, requires $r_{2h}\sim A^q$ and $v(r_{2h+1}-β A^{2q})>2dq$.
* L is the intermediate state after a noncancelling sign out of T. Its first order is $2d$ in terms of the preceding T order. Its even leading terms are powers of its new first coordinate and its odd terms have order $3dq$. Retain the previous sign difference for routing.
* P is the intermediate state after a cancelling sign out of T. Its first order is strictly above $2d$ in the preceding units. We make no prediction at that stop.

All four seeds enter Z on a zero, preserving the initial orders. This follows from E in Witt-memory.md, since the shifted bounds at odd and positive even positions are $3dq$ and strictly above $(9/2)dq$. A zero out of Z stays there at unchanged order. A sign $a$ out of Z enters $T_a$ at double order by the strict comparison of the scalar and shifted terms.

For a sign $a$ out of $T_β$, the even outputs have coefficient $β-a$ against $A^{2q}$ and the odd outputs start at $A^{3q}$. If $β\ne a$, this is L. Its zero leads to Z at unchanged order. Indeed, in the L units the odd bounds are $1.5dq$ and the even orders $dq$, so after shifting the bounds for Z hold. If $β=a$, the intermediate state is P. From either intermediate state, another sign $c$ gives $T_{β-a}$ at triple the original T order. The second shift takes $A^{3q}$ into the even positions and the previous even outputs into odd positions at scale $6dq$. The new scalar contributions have orders at least $4dq,8dq$. Thus the second sign is free, even following cancellation.

For split paths begin with one of the eight shortest witnesses W. The first zero preserves the post-witness orders. The bounds in bounds.py certify that after this zero the odd and next even bounds are at least $1.5dq,3dq$. Therefore a second zero preserves those orders and gives Z. All subsequent multipliers apply componentwise, preserving the mismatch for the two failed seeds. A finite prefix does not affect dimension.

## 3. Counting the paths

Keep the actual sign in the transition rule. For counting, combine the two nonzero T states as T and denote $T_0$ by U. L states with different signs have the same counts. In the order Z, T, L, P, U, the digit-count matrix is

$$
M=\begin{pmatrix}
1&2&0&0&0\\
1&0&1&1&0\\
1&2&0&0&0\\
0&0&0&0&2\\
1&0&2&0&0
\end{pmatrix}.
$$

For a check at every digit, forbid the transition into P, leaving the first three states reachable. For a check at least every second digit, allow P followed by either sign and skip the intermediate check. Their respective growth rates are the largest positive roots of

$$
λ^2-λ-4=0,\qquad λ^4-λ^3-4λ^2-12=0.
$$

The address dimensions of the constructed subsets are $\log_3 λ$, approximately **0.8561834341** and **0.9646137988** respectively. To see equality, at each state assign each permitted digit probability $v_j/(λv_i)$ where $v$ is the positive right eigenvector and $j$ its target. The probability of a specific length-$n$ path is bounded above and below by constant multiples of $λ^{-n}$. Distinct paths from a known start have distinct digit strings. Cylinder counting and the resulting mass bound give matching upper and lower dimensions. Both constructed families have Haar measure zero because $λ<3$. The full sets could be larger. Their dimensions are bounded above by 1, and positive measure is unresolved.

## 4. A scaling sequence beyond finite multiplier tables

For each of the four seeds, append

$$
012(01)^k0110,\qquad k≥0.
$$

I obtain the common scale $32·2^k-14$. This is a local derivation of a repetition law of the kind used in Atlas Milestone 10.1. Section 5 gives the calculation.

A deterministic finite-state machine multiplying fixed scalar edge weights and a final weight depending on its stopping state cannot output all these exact factors. After 012, repetition of 01 eventually cycles with period $p>0$. Along one residue class the ratio of outputs $p$ repetitions apart must then be constant, since the terminal suffix 0110 starts in the same state. But $(32·2^{k+p}-14)/(32·2^k-14)$ varies strictly with $k$. This excludes that model even for seed 35 alone. It does not exclude a finite Boolean recognizer. In fact the Boolean answer on this entire test family is yes. An affine register with update $x\mapsto2x+14$ and initial value 18 generates the displayed sequence.

## 5. Local calculation for the sequence

All terms below are in characteristic three. Write $O_c$ for order at least $cm$ in the current local parameter, where $m=v(A)$. Let $I=01$ and let $H$ denote the first coordinate after 0110. We show that applying I increases $v(H)$ by $8m$ and doubles $m$ along the indicated orbit. The initial state after 012 is L, by Z followed by 1 then 2. Its odd orders are exactly $1.5mq$ and even orders $mq$. The later states after each I are $T_1$, since L and T both enter Z on zero.

Write the input residual as $(A,B,C,R_3,\dots)$. After the zero write it as $(x,j,u,\dots)$ and after I as $(v,h,t,l,\dots)$. Here $v$ as an ordinary letter denotes a series. The zero update gives
$$
x=A+B,\qquad j=C-ABx,\qquad u=R_3+O_8.
$$
The carry at index 2 uses lower inputs of weights 1 and 3, with orders at least $m$ and $3m$. It starts at order at least $9m$. In particular $j=O_3$. The following expansions use the scalar terms checked in audit_algebra.py. For digit 1 the first five scalar coordinates through the indicated precision are
$$
-X^2,\quad X^4+X^5-X^7+O(X^8),\quad
-X^6+X^{10}+X^{11}+O(X^{12}),\quad
X^{12}+X^{15}+O(X^{16}),\quad -X^{18}+O(X^{24}).
$$

Thus $v=j-x^2$, $h=u+x^4+x^5-x^7-x^4j+O_8$ and the first coordinate after 011 is $g=h-v^2$. The next residual coordinate after 011 is $-x^6+O_8$, since $t=-x^6+O_8$ and the scalar and carry terms start at order at least $8m$. Adding the last zero therefore gives

$$
H=g-x^6+O_8=R_3+x^5-x^7-x^4j-j^2-x^2j-x^6+O_8.
$$

At the first L input $v(R_3)=4.5m$ and all other terms are later. Thus $v(H)=4.5m$ initially.

For the transport step put $Q=t-v^3$. Expanding the shift and scalar inputs gives
$$
Q=R_4-C^3+(ABx)^3+x^{10}+x^{11}+O_{12}.
$$
Indeed the shifted term into $t$ is $R_4+O_{12}$ and the scalar term is $-x^6+x^{10}+x^{11}+O_{12}$. The addition carry at index 2 has order at least $12m$ by weights. At the initial L input this gives $Q=O_9$. At all later inputs $R_4=C^3+O_{12}$. To check preservation, the new index 4 is $-x^{18}+O_{24}$ by the shifted index 6 bound $27m$, the scalar expansion and the lower-coordinate carries (at least $36m$). The new $t^3$ agrees to this precision. Since the new scale is $2m$, this proves the stated comparison. At the later inputs $B=O_2$, so $Q=x^{10}+x^{11}+O_{12}$.

Similarly $l=h^3+O_{13.5}$ initially and $l=h^3+O_{16}$ subsequently. The shifted index 5 has order at least $13.5m$ initially and $18m$ thereafter. The scalar terms at 12 and 15 match the cube of $h$ to the required orders. Carries at index 3 are at least $18m$.

Apply the displayed formula for H to the new input $(v,h,t,l)$. Replace $l$ by $h^3$, $h$ by $v^2+g$, and $t$ by $v^3+Q$. Direct expansion gives
$$
H_{\rm next}=(v^4-v^5)g-v^2Q+O_{13.5}
$$
initially, and the remainder is $O_{16}$ at all subsequent steps. The script checks this polynomial reduction with weights $(2,4.5,9)$ and $(2,6,10)$ for $(v,g,Q)$ respectively. The latter weights apply by induction once $6m<v(H)<8m$.

Initially the $v^2Q$ and $v^4x^6$ terms are later than $12.5m$, giving $v(H_{\rm next})=12.5m$. At the later inputs $C=A^3+O_4$ because $t=-x^6+O_8$ and $v^3=-x^6+O_9$ in the preceding units. Hence $j=x^3+O_4$ and $v^2=x^4+x^5+O_6$. The contribution $(v^4-v^5)x^6-v^2Q$ vanishes modulo $O_{16}$. Substituting $g=H+x^6+O_8$ gives the claimed order increment $8m$. This keeps the new order strictly between six and eight times the new scale. Summing from $m=4d$ for seed order $d$ gives $(32·2^k-14)d$.

The calculations concern the readout at a specified stop, with padding zeros retained. Removing the last zero changes the claim.
