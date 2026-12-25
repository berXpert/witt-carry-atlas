# Repairing the last reading at seven digits

Base `9ba1df1e5dd67edb4dfbbe8657cbc589c80c825d`.
Written argument with finite tests on the [central tables](../central/README.md).

The single scalar **$f_n+f_2$ attains all 44 internal rank ceilings**
at lengths three through ten. At seven digits the unrecombined last
reading had rank 26 instead of 27. Here adding the second reading
restores rank 27 even though the fixed-zero square stays singular.
For the vector of all readings this addition is an invertible output
operation and changes no cut rank.

## What the early readings can change

Over a prime field put $N=n-1$, $a=\lfloor N/2\rfloor$,
$b=N-a$. Consider triangular readings
$f_i=c_i X_i+g_i(X_1,\ldots,X_{i-1})$, $c_i\ne0$, and take
$$
h_\theta=f_n+\sum_{i=1}^{a+1}\theta_i f_i,\qquad n\ge3.
$$
At either central cut $j\in\{a,b\}$ each added reading is a sum of a
prefix function and a suffix function. This also holds at the
[fixed square](../late/README.md) obtained by fixing the final digit
and, when present, the middle digit of the first N to zero. Therefore
the square changes by $P\mathbf1^T+\mathbf1 R^T$ and its rank changes
by at most two. **Boundedness of the square defect is invariant**
under all such additions, even when the coefficients vary with length.
These changes cannot resolve the open boundedness question.

Write $x$ for a prefix of length j and y for the remaining digits
except the last. Define the column space
$$
W_j=\operatorname{span}\{\mathbf1,\ f_n(x,y,0)-f_n(x,0,0)\text{ for all }y\},
\qquad B_\theta(x)=h_\theta(x,0,0).
$$
The scalar rank at j is exactly
$$
s_j(\theta)=\dim W_j+\mathbf1_{B_\theta\notin W_j}.
$$
Indeed the last digit supplies a nonzero constant difference. The
added readings change each y-difference only by a constant, leaving
$W_j$ unchanged. The only remaining generator is the baseline column
$B_\theta$. Thus the unrestricted central rank changes by at most one.

## A simultaneous repair criterion

The ceiling at j is $u_j=\min(p^j,1+p^{N-j})$. It suffices to
reach it at a and b. Full row rank at a propagates left by restricting
a putative relation to each next digit. At a right cut, relations among
the suffix columns with last digit zero and the constant are exactly
coefficient vectors on suffix strings whose image is constant. At
a cut one step earlier each such vector gives p independent copies
supported on the p possible leading suffix digits. More generally
the relation dimension multiplies by at least p on moving left.
At b the dimension is zero if $a<b$, or one if $a=b$, provided
$s_b=u_b$. Thus every later internal cut has zero relation dimension.

At either tested cut the following alternatives exhaust the cases.

* If $\dim W_j=u_j$, every choice works.
* If $\dim W_j<u_j-1$, no choice works.
* Otherwise the bad choices solve $B_\theta=0$ modulo $W_j$.
  This is an affine system, possibly inconsistent. When consistent
  its codimension is the rank of the added baseline columns modulo
  $W_j$.

For $p>2$, if each cut can be repaired separately, both can be repaired
simultaneously **using at most two early readings**. For each cut failing
at zero select one coordinate whose baseline column survives modulo
$W_j$. Restrict the parameters to those coordinates. Neither bad set
covers that space, and two proper affine subspaces cover at most $2/p$
of it. This proves the claim, including the case of coincident cuts.

## Exact ternary classification on the measured lengths

| Length | Condition for all internal ranks to reach the ceiling |
|---|---|
| 3 | $1+\theta_1+\theta_2\ne0$ |
| 7 | $\theta_2+\theta_3+\theta_4\ne0$ |
| 4, 5, 6, 8, 9, 10 | Every choice works |

For seven digits, write M for the original 27 by 27 square and u,v
for the left and right kernel vectors given in the [replay](check.py).
Both sum to zero. Here $\dim W_3=26$, and u annihilates this space.
Its pairings with the first four baseline columns are $0,2,2,2$.
This gives the stated condition. The square obeys a finer identity
in lexicographic order:
$$
\det M_\theta=\theta_4(\theta_2+\theta_3+\theta_4).
$$
Indeed its determinant has degree at most two by multilinearity,
since the added columns lie in the span of P and the constant.
If $\theta_4=0$, v still lies in the right kernel. If the second
factor vanishes, u still lies in the left kernel. These statements
hold over extension fields as well, so both linear factors divide
the determinant polynomial. The value at $\theta_4=1$ with the
other parameters zero is one. In particular adding $f_4$ restores
both ranks, whereas adding $f_2$ restores only the unrestricted rank.

Run `python3 research/chapter16/defect/check.py /tmp/table14-` with the
same lexicographic tables as the central tests. The [output](results.txt)
lists n, j, ceiling, dimension of W, rank of the early columns modulo W,
and whether a baseline in W exists. The replay checks all choices at
lengths three and seven, uses the affine test elsewhere, and separately
computes every internal rank for $f_n+f_2$. No all-length saturation
claim is inferred from these tables.
