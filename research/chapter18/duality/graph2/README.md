# D2 · Extending a reading of the retained residual

[Forecast](prediction.md) · [K1 graph](../../contact-class/README.md) · [D1 polar pairing](../README.md)

**An extra earlier coefficient can obstruct equivariance even when
the reading has even degree.** In the full graph a retained cube at
the beginning of a tail is exceptional. Both it and the following
degree admit tangent-invariant readings. In the first Frobenius
quotient this exception disappears.

This is a linear result on all jets over $k=\mathbf F_3$. It does
not require the word equations. The final application uses K1's
existing word data. All upper cuts are exclusive.

## 1. The dual filtration

Let $L\ge1$, $q=\lceil L/3\rceil$, $F(u)=u^3$ and put
$J_L=k[[t]]/(t^L)$. Allow zero jets at length zero. Write $P_L$
for the polar dual with basis $e_i=t^{-i-1}dt$, $0\le i<L$.
The adjoint $C:P_L\to P_q$ reads $(C\eta)_j=\eta_{3j}$.
On $J_q\oplus J_L$ the map $p(E,V)=V+FE$ is split by $H\mapsto(0,H)$
with kernel $(u,-Fu)$. Thus
$$
 p^\vee\eta=(C\eta,\eta),\qquad
 \langle(C\eta,\eta),(E,V)\rangle=\operatorname{Res}((V+E^3)\eta).
$$
This exhausts the graph annihilator, since vanishing on every u
determines the first reading from the second. With the extra
boundaries $(0,F^b v)$ of K1's $Q_b$, $b\ge1$, also require
$C^b\eta=0$. Each C rounds its target length up after division by
three. Equivalently retain exactly the indices not divisible by
$3^b$. In the full graph retain **every** index, including zero.

Let $W_L$ be either quotient in its residual coordinates, and
$U_d(L)=\ker(W_L\to W_d)$ for $0\le d\le L$. The dual of this tail
is the above graph annihilator modulo its included length-d part.
Indeed each lower reading pulls back by zero extension in both
components, and precisely these readings vanish on the tail. For
a retained new degree i, going from cut i to $i+1$ adds the pair
$(0,e_i)$ if $3\nmid i$, and $(e_{i/3},e_i)$ otherwise. The latter
is exactly when the root precision grows. If i is removed there is
no new residual reading even if the root precision grows. These
formulas prove the reduction squares on a basis, including cut zero.

## 2. Characters and extension

Let $f=\varepsilon t+\cdots$, $\varepsilon=\pm1$. Act by
$\varepsilon^\tau S_f$ where $S_f v=v(f)$ and $\tau=0$ for K1.
The optional twist $\tau=1$ acts on **both** graph entries.
Cubing commutes with this action. By D1 the simultaneous polar
action is twisted differential pullback, while the transpose uses
the inverse parameter. A reading of character c satisfies
$\ell(\varepsilon^\tau S_f v)=\varepsilon^c\ell(v)$, with exponents
modulo two. Tangent invariance means testing just $\varepsilon=1$.

**Tail theorem.** On $U_d(L)$ take the distinct indices in
$$
 \{d,\ d+\mathbf1_{3\mid d}\}
$$
that are retained and below L. Their coefficient readings form a
basis of the tangent-fixed dual. For character c keep only indices
with $i+\tau\equiv c\pmod2$. Scalar invariance means $c=0$.

Indeed the first slot transforms diagonally. If d is divisible by
three, $f^d$ is a cube and cannot feed $d+1$, even when $d=0$.
The latter slot therefore also transforms diagonally. Let r be
the first index at least d prime to three. If $r<L$, for each
retained $j>r$ the difference
$$
 (t+t^{j-r+1})^r-t^r=r t^j+\text{higher terms}
$$
belongs to the span of tangent differences. Descending induction
forces every invariant reading to kill each such j. If $r\ge L$
there are no further slots. Diagonal substitution gives the character
rule. This also proves the result when a quotient skips d.

Three extension problems now have different answers.

* **Increase precision.** Pullback along $W_{L+1}\to W_L$ always
  inflates readings and preserves their characters. A new top
  coefficient at L, defined initially on the kernel, extends
  equivariantly to $U_d(L+1)$ precisely if retained and no index
  prime to three lies in $[d,L)$. Here and below a missing slot gives
  no nonzero reading to extend. Thus the corresponding dual sequence
  splits as parameter representations exactly in the stated case
  for a nonzero kernel. A lift of the top reading is a section
  because the new line has character $L+\tau$.
* **Relax the earlier vanishing condition.** Restrict invariant
  readings from $U_d(L)$ to $U_{d+1}(L)$. For $3\mid d$ this is
  onto, with kernel spanned by $e_d$ if retained and zero otherwise.
  For $3\nmid d$ the image is zero and the kernel is the first
  line. Apply the character filter to each assertion. Across several
  steps the image is zero as soon as any added degree is prime
  to three, and otherwise restriction is onto. At $L=3$ the reading
  $e_2$ on $U_2$ already fails to extend over degree 1 since
  $S_{t+t^2}t-t=t^2$. This is the smallest failure. At length two
  the only possible earlier degree is constant.
* **Restore a Frobenius layer.** In $U_d(Q_{b+1})\to U_d(Q_b)$ the
  kernel is the image under $F^b$ of the Paper I tail starting at
  $\lceil d/3^b\rceil$ and ending before $\lceil L/3^b\rceil$.
  Here $U_d(Q_b)$ denotes the tail of the length-L quotient.
  The monomial indices are $3^b k$ with $3\nmid k$, and substitution
  commutes with $F^b$. If nonempty, this kernel has just one
  tangent-invariant reading up to scale, its first index j, by the
  theorem on the reduced tail. Its character is $j+\tau$ since
  $3^b$ is odd. It extends to the larger tail iff $j=d$.
  Otherwise $j-1$ is present and prime to three. No lower correction
  can cancel its contribution to j. Readings killing the kernel
  factor uniquely through the smaller quotient by surjectivity.

For [Paper II offsets](../../synthetic2/README.md#2-the-difference-between-transports)
the odd shifts 405 and 1215 give twist one through length 27.
On $R_1=I-F$ the constant kernel and constant cokernel therefore
carry the sign. Their dual generators carry the same sign, since
$\varepsilon^{-1}=\varepsilon$. Evaluation at zero extends the
kernel reading, and the cokernel reading pulls back to $e_0$.
Neither gives a nonzero invariant scalar for both signs. For
$R_{-1}$ both endpoints vanish by [D1](../README.md).
K1's unshifted graph instead has ordinary constants. Even on K1's
centered interval $[-M,M)$ one must track the shift. Writing
$H=t^{15M}Z$, substitution acts on Z by $(f/t)^{15M}Z(f)$.
The multiplier equals $\varepsilon$ modulo $t^{3M}$ by Frobenius,
enough despite the negative lower endpoint. Hence the character
of offset r is $\varepsilon^{1+r}$, equal to the absolute sign
at $15M+r$.

## 3. K1 controls and scope

At $M=6561$ the [K1 controls](../../contact-class/README.md#3-two-failures-on-actual-histories)
have leading absolute degrees 98658 and 98874. They equal
$3^5\cdot406$ and $3^3\cdot3662$ respectively. The first tower
levels retaining them are 6 and 4. Both are even, so the leading
reading is scalar on its tail. For either h, adding just $h-1$
prevents equivariant extension even in that first retaining quotient.
The tangent substitution $t+t^2$ feeds the preceding monomial into
h with coefficient 2. This concerns the full linear tail. It does
not produce an arithmetic history with that preceding term or
exclude nonlinear recovery on the word locus.

## Replay

From the repository root run

~~~sh
python3 -B research/chapter18/duality/graph2/check.py
~~~

[The check](check.py) computes graph ranks and dual inclusions and
checks 836 tails for $1\le L\le19$, every d, full graph and
$b=1,2,3$. It uses both signs and $f=\pm t+c t^{1+s}$ for
$c=1,2$, $1\le s\le L$, with binomial expansion. Tangent difference
ranks check for hidden linear combinations. It tests restriction,
both adjacent tower kernels and the K1 degree arithmetic.
[Output](expected.txt) uses the frozen K1 offsets. No new word
enumeration or universal orbit claim is involved.
