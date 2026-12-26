# The binary derivative and the available function space

Base `0bd679ca31f6d7133ccf098f25177ccd6ec6448f`. This formalizes
the compatibility test in the [capacity argument](../capacity/proof.md)
for the actual binary Witt response.

[Flip.lean](../../../lean/WittCarryAtlas/Bit16/Flip.lean) proves the
first Teichmüller carry is $-ab$ over any commutative ring.
The proof cancels two over a characteristic-zero polynomial ring and
then specializes the identity by naturality. The Atlas digit recurrence
therefore gives an unconditional polynomial identity in characteristic two,

$$
A(w1)+A(w0)=A(w).
$$

The theorem `flip_coeff` takes any degree, including zero.

[Space.lean](../../../lean/WittCarryAtlas/Bit16/Space.lean) treats
a prefix $u$ of length $s$, another $t$ bits $v$, and a final bit $b$.
Write $m=s+t+1$. The function $h$ is compatible exactly when
$h(u,v,1)+h(u,v,0)$ depends only on $u$. The functions have the
unique representation

$$
h(u,v,b)=a(u,v)+b g(u).
$$

The theorem `capacity` gives dimension $2^{s+t}+2^s$.
For a genuine coefficient, `coeff_test` proves compatibility is
equivalent to prefix dependence of that same degree one level earlier.

[Site.lean](../../../lean/WittCarryAtlas/Bit16/Site.lean) takes the
existing suffix row space $P$ as input. It assumes the rows have the
form $a(v)+bc$ and $P$ has dimension $2^t+1$. Under those hypotheses,
`simultaneous` proves adding all rows of an arbitrary family preserves
rank exactly when every new output is compatible. The theorem
`refine_prefix` preserves compatibility when more digits are fixed.
The theorem `jump` proves a failing output increases rank by at least
one even without the dimension hypothesis, provided the original rows
have the stated form.

These are function-space and cut-rank results. Saturation of the pivot
rows at a given site, the spanning claim for a scheduled collection of
Witt coefficients, and optimization over output sites remain separate.
