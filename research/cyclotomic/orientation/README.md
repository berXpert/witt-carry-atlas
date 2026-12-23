# 13.11 · A bordered height matrix for the normalized pairing

Astra Lean · `codex/lean-13-11` · fetched base `fd73ce16bab64571479b93ccfae3dc4944597161`

The [13.10 divided elliptic-unit pairing](../points/README.md) supplies two values $x=C(P)$ and $y=C(Q)$. We give an equivalent determinant test for the exact normalization. It suffices to construct a primitive relation in a three-dimensional pairing at unbounded precisions, with no compatibility required between the relations. **The existence of those relations remains open.** The [Lean file](Orientation.lean) proves the integer implications at arbitrary precision and checks the supplied seven trits.

## The matrix from rational points

Use the [13.6 heights](../normalization/README.md) on the full basis $P,Q$, Bernardi matrix $B$, elliptic logarithms $z$, $\ell=\log_3(4)$ and $F\omega=3f\eta$. Set
$$
 G=\frac{B-zz^t/f}{\ell}=\begin{pmatrix}a&b\\ b&c\end{pmatrix},
 \qquad \rho=\binom rs=-2z/3,\qquad
 d=\det G,\qquad m=\rho^t\operatorname{adj}(G)\rho.
$$
These are integral since $3\mid B,z$ and $f,\ell/3$ are units. The height on the strict vector $(-s,r)^t$ is $m$. The rank-one correction to $B/\ell$ drops out of this height. The determinant of $G$ is
$$
 d=\ell^{-2}\left(\det B-z^t\operatorname{adj}(B)z/f\right)=R^+/2
$$
by the plus row of 13.6. See `shear` for the polynomial calculation. The identity with the actual heights uses the conventions of those earlier chapters. Under an integral basis change $U$, $G$ becomes $U^t G U$, $\rho$ becomes $U^t\rho$, and both $d,m$ scale by $\det(U)^2$ by `basis`. On another full integral basis $d,m$ are unchanged. A proper sublattice needs its index correction.

Put $X=(x,y)^t$. The matrix of interest is
$$
 H_X=\begin{pmatrix}
 a&b&x\\ b&c&y\\ x&y&16dm
 \end{pmatrix}.
$$
Every entry except the two divided values and their symmetric copies comes from the points and the fixed curve conventions. In particular the bottom right entry is computed **before** the comparison. The coefficient 16 is the square of the target factor 4, from $R^+=2d$ and the proposed $u=2$. Its use tests this target. It does not deduce that factor from duality.

## Criterion and proof

For the actual functional, 13.10 gives $X=-u(2d)\rho$, so $ry-sx=0$. The first trits below imply that $d,r,m,x-4dr$ are units. Write $Q(v)=v^t\operatorname{adj}(G)v$. Then
$$
 \det H_X=16d^2m-Q(X).
$$
In particular if $X$ is on the logarithm line, $\det H_X=4d^2m(4-u^2)$. The correct sign is fixed by $x-4dr$ being a unit. This distinguishes the two roots even at finite precision.

The theorem `criterion` works without supplying $u$. For any $N$ and integer lifts of the entries, assume $ry-sx\equiv0\bmod3^N$ and $r,m,x-4dr$ are units. Then
$$
 \det H_X\equiv0\bmod3^N\quad\Longleftrightarrow\quad
 X\equiv-4d\rho\bmod3^N.
$$
Indeed,
$$
 -r^2\det H_X=(x+4dr)(x-4dr)m+
   (ry-sx)(a(ry+sx)-2brx).
$$
Cancel the unit factors and use $ry\equiv sx$ to recover the second component. If $d$ is also a unit, `recover` shows that the first component alone recovers $u\equiv2\bmod3^N$ given $x\equiv-u(2d)r$.

A possible route to the comparison is to construct a relation
$$
 H_X(j,k,1)^t\equiv0\bmod3^N.
$$
The first two equations have a unique solution since $G$ is invertible. The third asks for a norm identity $X^tG^{-1}X=16dm$ at the chosen precision. A primitive null vector necessarily has unit last coordinate since reduction of its first two equations would otherwise force the entire vector to be zero modulo 3. After normalizing the last coordinate to 1, `null_relation` and `enough` give the determinant conclusion and the scalar residue. Conversely the proposed exact value of $X$ gives the explicit first two coordinates $4\operatorname{adj}(G)\rho$ by `kernel`.

The theorem `cofinal` requires just a coherent scalar stream and such relations at arbitrarily high precisions. Given any $n$, choose a successful $N\ge n$ and reduce the recovered scalar modulo $3^n$. In $\mathbf Z_3$ these congruences for every $n$ imply $u=2$. Using the explicit predicted null vector as the construction would require the very comparison one seeks. A proof via a height or reciprocity law would need to supply the third equation independently.

## Finite checks and the generator obstruction

Use the [13.10 arithmetic and pairing transcript](../points/replay.txt) modulo 2187. The triples for $B/3$ and $zz^t/9$ are values at $P,Q,P+Q$. Treating the second column as the mixed entry gives a wrong determinant. Polarizing gives upper triangles $(546,1990,1102)$ and $(2173,1432,1618)$. With $f=1289$, $\ell/3=664$ modulo 2187, `polarization` checks the resulting matrix using cleared unit denominators. Then `supplied` checks
$$
 \rho\equiv(653,692)^t,\quad d\equiv1652,\quad m\equiv275,\qquad
 \begin{pmatrix}1917&682&2114\\682&523&281\\2114&281&1399\end{pmatrix}
 \begin{pmatrix}993\\1615\\1\end{pmatrix}\equiv0\bmod2187
$$
with the coordinates and divided values as inputs. In particular $(d,m,r,x-4dr)\equiv(2,2,2,1)\bmod3$. The calculation is a check on supplied residues, with no new elliptic-unit evaluation.

For every $N\ge1$, multiply the proposed $X$ by $v=1+3^N$. The new pairing agrees on every linear combination of the points through that precision and still kills the strict vector exactly. Yet by `rescale` its determinant becomes
$$
 (1-v^2)16d^2m,
$$
of valuation exactly $N$ by `ambiguity`. Such a unit rescaling preserves the module generated by the functional. It need not preserve the specified reciprocity normalization. The counterexample concerns what the finite tests and the generated module can establish.

## Replay and scope

From the repository root with Lean 4.30.0 and Std run

```sh
(cd lean && lean -DwarningAsError=true ../research/cyclotomic/orientation/Orientation.lean)
```

The file prints the axioms of all 18 theorems. Integer cancellation follows the [13.9 proof](../rigidity/Unit.lean). The statements concern polynomials and divisibility over integers. Interpreting the entries as curve heights, identifying the functional, obtaining its values and passing from compatible residues to $\mathbf Z_3$ are external steps.
