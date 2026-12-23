# 13.13 · The next Artin trit

Astra Lean · `codex/lean-13-13` · fetched base `a46de1d14c06f2a34e76f01c23368da5818e2d89`

[Lift.lean](Lift.lean) proves an induction criterion for $u=2$ at the level of integer rows. It also proves a limitation. Even exact fiber sums and zero augmentation allow **any infinite sequence of derivative carries**. A proof needs further arithmetic information about the actual row.

## The carry from three children

Let $N=3^n$, $n\ge1$. Use the [auxiliary dual from 13.12](../norm/README.md#cross-pairing-and-the-missing-norm) and form
$$
 z_i=[\gamma^i Z_n,X_{1,n}]_n,\qquad
 D_N(z)=-\sum_{i<N} i z_i,\qquad A_N(z)=\sum_{i<N} z_i .
$$
These are the [13.12 derivative conventions](../derivative/README.md#local-input-and-orientation). Write $y$ for the next row. The projection formula for the two compatible systems gives the fiber sum in $\mathbf Z_3$ by summing over the kernel of order three. Thus integer representatives at precisions $N,3N$ satisfy `Child` for some integers $r_i$,
$$
 y_i+y_{i+N}+y_{i+2N}=z_i+Nr_i,\qquad 0\le i<N.
$$
The arithmetic identification and compatibility are inputs external to Lean. Arbitrary duals chosen separately at each level need not satisfy this hypothesis.

By expanding $-(i+bN)$ in each block $b=0,1,2$, `transition` gives
$$
 A_{3N}(y)=A_N(z)+NA_N(r),\qquad
 D_{3N}(y)=D_N(z)+NC,\qquad
 C=D_N(r)-\sum_{i<N}(y_{i+N}+2y_{i+2N}).
$$
These are integer equalities. Omitting $D_N(r)$ fails even for the zero modular parent. Take $N=3$, $z=0$ and $y_1=3,y_0=-3$ with all other entries zero. Both upper blocks vanish, yet $C=-1$. Changing the lift of the parent changes its quotient and carry together.

## From a signed local power to its successor

Write $v=D_N(z)$, $w=D_{3N}(y)$ and take one lift $p$ of $e(P)$ through precision $3N$. Assume a signed projection of the [local matching exponents](../local/README.md#from-the-artin-functional-to-a-power-test) with the alternating orientation
$$
 pj-cv=Nk,\qquad pj'+cw\equiv0\pmod{3N},\qquad c=\pm(-1)^n1360 .
$$
Use a fixed convention sign throughout. The factor $p$ undoes the calibration of the auxiliary dual. These signed projections are assumptions here. The square test by itself permits separate signs at each level.

For $j'=-j+Nd$, the child relation holds precisely when $pd+cC-k\equiv0\pmod3$ by `exponent`. More strongly, if $hp\equiv1\pmod{3N}$, `unique_exponent` proves that the child relation is equivalent to
$$
 j'\equiv-j+Nh(k-cC)\pmod{3N}.
$$
This includes the reduction $j'\equiv-j\pmod N$. No parent quotient can be discarded. With the reported representatives $1,5,13$ the raw increments $(j'+j)/N$ are $2,2$. The oriented representatives $(-1)^n j$ are $-1,5,-13$ and their increments are $2,-2$. The theorem `recorded` checks the raw increments and the normalized squares $1,7,16$ modulo $3,9,27$ respectively. It takes the exponents as data.

## The calibration that would force equality

Under the [13.11 height comparison](../numerators/README.md#one-vector-in-all-three-calculations), $v\equiv e(k_{\rm Kato})\pmod N$ and $e(\epsilon k_{\rm Kato})=mu$ for $m=4q/\lambda$ a unit. Thus take $b=\epsilon$ and $a=m$, or clear denominators with $b=\epsilon\lambda$ and $a=4q$. Use coherent lifts $a'=a+Ng$, $b'=b+Nf$. With the old residual $bv-2a=NK$, `next_digit` gives
$$
 3N\mid b'w-2a'
 \quad\Longleftrightarrow\quad
 3\mid K+bC+fv-2g.
$$
Indeed the next residual divided by $N$ equals $K+bC+fv-2g+NfC$. The coefficient of $C$ is a unit, so exactly one carry class works. The theorem `all_levels` proves the equivalence between every calibrated congruence and every conditional digit test given the first trit. Its index starts at zero, with `size 0` equal to 3. For fixed $b=\epsilon$ the open arithmetic statement reduces to
$$
 \epsilon C\equiv 2g-K\pmod3
$$
at each successful parent of the actual elliptic-unit system. If proved uniformly, this would imply $u=2$ by separation in $\mathbf Z_3$.

## Why ordinary distribution does not close the induction

Given any parent, copy it into the first block. Add $s$ to entry zero and place $-s$ at entry $N$, filling all remaining entries with zero. Every fiber sum is exact and augmentation is unchanged. The derivative increases by $Ns$. The theorem `unrestricted` iterates this operation for an arbitrary sequence of integers $s_n$. In particular one can preserve any finite initial segment of such a tower and change the next trit freely. These examples concern abstract rows. They make no claim to realize Robert units, Kato classes or the interpolation conditions.

## Reproduce

From the repository root, using the pinned Lean 4.30.0 and Std alone, run

```sh
(cd lean && lean -DwarningAsError=true ../research/cyclotomic/lifting/Lift.lean)
```

All 18 theorems print their axiom dependencies, contained in `propext`, `Classical.choice` and `Quot.sound`. The row identities have no finite cutoff. No new field computation or unconditional proof of $u=2$ is claimed.
