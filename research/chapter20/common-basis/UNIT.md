# Two partner matrices determine a whole family

At width four we gave [the common-basis finder](wittcommon/orthogonal.py) only **two arrays**. The inferred splitting also worked for 52 further matrices. Using the multiplication rule to specify their order, we could even predict the entries of those 52 matrices from the first two. Below is an exact explanation for that behavior at any width, including singular matrices.

## The width-four experiment

Let $n=3^m$ and let $f$ be any real table indexed by the residues modulo $n$. Write

$$
A_k[i,j] = f(kij \bmod n),\quad 0\le i,j<n.
$$

We used $m=4$ and row 1 of the [Chapter 20 modular table](../data/81.csv) as $f$. The code checks the entire $A_1$ against the archive. The inputs $A_1,A_2$ are symmetric but their commutator has Frobenius norm 360.600, so they cannot be simultaneously diagonalized. A useful shared basis can leave *small blocks* coupled.

The fitter received $A_1$ and $A_2$ without $f$, digit metadata or any address permutation. It found **nine scalar blocks and 36 two-dimensional blocks**. We froze the basis before evaluating any other multiplier.

| Test | Maximum relative Frobenius error |
|---|---:|
| Reconstruct the two fitting inputs | $3.55\times 10^{-14}$ |
| Project all 52 remaining unit multipliers into the same blocks | $4.30\times 10^{-14}$ |
| Predict those 52 from the first two by the recurrence below | $4.41\times 10^{-14}$ |
| Project multiplier 3, a nonunit, into the same blocks | $0.5305$ |

The last test fails by a wide margin. Multiplication by 3 merges addresses. The theorem below covers only units. For a fixed orthogonal basis and block partition, the off-block Frobenius norm is the smallest achievable reconstruction error, since discarding the off-block entries is an orthogonal projection.

The dense basis costs $81^2=6{,}561$ real scalars once. Each additional member takes $9+36\cdot 4=153$ scalars. Storing all 54 in these coordinates therefore takes 14,823 real scalars versus 354,294 for all the dense arrays. These counts omit Python metadata and scratch space. A known generating table $f$ is smaller still. The interest here is recovering shared coordinates that support products directly from two arrays.

## Why planes suffice

**Research argument over the reals.** Put $A=A_1$ and define the orthogonal permutation $P e_j=e_{2j\bmod n}$. Then

$$
A_{2^t}=A P^t,\qquad A P=P^\top A.
$$

The second identity follows by doubling either factor of the same product. The powers of two visit every unit modulo $3^m$. Indeed, $4-1=3$, and if $x=1+3^j u$ with $j\ge1$ and $3\nmid u$, cubing raises the exact power of three in $x-1$ by one. Raising to an exponent prime to three leaves it unchanged. Every exponent giving 1 modulo three is even, so the order of two modulo $3^m$ is $2\cdot3^{m-1}$, the full unit count.

The matrix $A$ is symmetric and commutes with $P+P^\top$. On the eigenspaces of $P$ for $+1$ and $-1$ we can diagonalize $A$. The address zero is fixed. Among the nonzero addresses each possible number of trailing ternary zeros gives one even cycle, because two generates the units at the remaining width. Thus the two eigenspaces have respective dimensions $m+1$ and $m$.

Every remaining eigenspace of $P+P^\top$ has eigenvalue $2\cos\theta$ with $0<\theta<\pi$. On it set

$$
J=(P-\cos\theta\,I)/\sin\theta.
$$

Here $J^\top=-J$, $J^2=-I$ and $AJ=-JA$. For every orthonormal positive-eigenvalue vector $x$ of $A$, its mate $Jx$ has the opposite eigenvalue. Since $J$ is orthogonal and invertible this accounts for all negative-eigenvalue vectors as well. In the kernel of $A$, choose a unit vector $x$, pair it with $Jx$, and repeat on their invariant orthogonal complement. On each such plane $P$ is a rotation and $A$ has diagonal $(\lambda,-\lambda)$.

This constructs a common real basis with $2m+1$ scalar blocks and $(3^m-2m-1)/2$ planes for **every** $f$ and $m\ge1$. Zero planes can split further. The calculation proves existence. A bounded floating-point search can miss a split.

## Why the first two suffice

Let $B=A_2$ and $A^\dagger$ be the symmetric pseudoinverse of $A$. Set $S=A^\dagger A$ and $T=A^\dagger B=S P$. Since $A^2$ commutes with $P$, its support projector $S$ commutes with $P$ as well. Then for each $t\ge0$,

$$
C_0=A,\qquad C_{t+1}=C_t T,\qquad C_t=A P^t.
$$

Indeed $A S=A$, so $A P^t S P=A P^{t+1}$. Any exact common orthogonal block splitting of $A,B$ is also a splitting of $A^\dagger$, computed separately on each block. Hence **every** such splitting reduces all the $C_t$. The recurrence needs the unit order to name each prediction. It cannot tell us which held-out label the user intended without that information.

Products also retain a simple structure, for example

$$
(A P^r)(A P^s)=A^2 P^{s-r}.
$$

This explains why the two-dimensional planes can carry noncommuting operators. Reversing the factors reverses the rotation. In floating point the recurrence may be sensitive to small singular values. The replay sets inverse eigenvalues to zero below $81\,\epsilon_{64}\Vert A\Vert_F=1.007\times10^{-12}$ in magnitude. The reported errors are measured on this instance.

## What the automatic search does

The generic real-valued solver normalizes the inputs separately and diagonalizes a random linear combination of their symmetric parts. Every common orthogonal reducing projector commutes with this combination. If its spectrum is simple, every such projector is diagonal in the chosen coordinates. Connect two coordinates when any member couples them in either direction. In exact arithmetic the connected components then give a finest shared block decomposition. The solver tries additional weighted $A_i^\top A_i$ terms if eigenvalues repeat. For unresolved repetitions it can solve $XA_i=A_iX$ for symmetric $X$ by singular value decomposition, capped at side 16 and 4,000,000 entries in the constraint matrix.

By default the solver uses seed 35. In the transformed arrays it first links entries above $10^{-10}$ times each member's Frobenius norm. If a proposed split fails reconstruction it retries with this threshold divided by $n$. The accepted reconstruction of every nonzero member must have relative Frobenius error at most $10^{-10}$. The zero matrix must reconstruct to zero. The optional **extend** method checks new members in the frozen coordinates and declines on a mismatch. A small one-step error need not remain small after many products.

A repeated-copy stress test illustrates the cutoff. With three matrices generated by the helper **hidden** in the [tests](tests/test_orthogonal.py), seed 35 and **repeat=True**, eight identical two-dimensional blocks hidden by a random orthogonal change were recovered via the commutant. Nine copies exceeded the bounded fallback and the search returned no plan in this run. Even a successful fit pays for a dense $n\times n$ basis. Converting a vector still takes quadratic work, so sharing it across a chain matters.

## Replay

Run from the common-basis package directory with NumPy and assertions enabled.

~~~sh
PYTHONPATH=. python3 -B examples/orthogonal.py
PYTHONPATH=. python3 -B -m unittest discover -s tests -p test_orthogonal.py -v
PYTHONPATH=.:tests python3 -B - <<'PY'
from test_orthogonal import hidden
from wittcommon.orthogonal import discover
for copies in (8, 9):
    p = discover(hidden([2]*copies, repeat=True))
    print(copies, (p.method, p.widths) if p else None)
PY
~~~

The numerical replay used Python 3.12.13 and NumPy 2.5.4. [Example source](examples/orthogonal.py) and [solver](wittcommon/orthogonal.py) are part of the common-basis investigation from base 4139cae1322ade352f797564576cad01268fa247. The proof is a research argument. These checks are finite numerical evidence, with no Lean formalization.
