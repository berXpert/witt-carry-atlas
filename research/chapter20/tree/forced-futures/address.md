# The same polynomial on two different spaces

[Signed profiles](signed-profile.md) · [Learning coordinates](../../basis/FINDINGS.md) · [Chapter 21](../../../chapter21/README.md)

The question from Chapter 21 is which distinctions survive the next permitted query. For the 81-address table we can ask it exactly, without training a model.

## The doubling quotient

Take the archived [matrix A](../../data/81.csv) over the field of three elements. Its entries depend on ij modulo 81. Let P take coordinate i to the reading at 2i. Then PA is A with permuted columns, so P acts on the quotient by the image of A. The quotient has dimension 24. Its two primary components are found independently of polynomial elimination by computing

$$
d_k(u)=81-\operatorname{rank}[ A\mid(P-uI)^k ].
$$

This is the dimension left after quotienting further by the image of the kth power. Its first differences count chains of length at least k. Since P has order 54, in characteristic three its only possible roots are 1 and −1. [doubling.py](doubling.py) gives the following exact values.

| u | d₁ through d₉ | Chain lengths | Total |
|---|---|---|---:|
| +1 | 4,6,7,8,9,10,11,11,11 | 1,1,2,7 | 11 |
| −1 | 3,6,8,9,10,11,12,13,13 | 2,3,8 | 13 |

Now apply the polynomial (1+P)² on this quotient. Its ranks at iterations 0,1,2,3,4 are **24,18,15,13,11**, then 11 forever. It acts invertibly on the +1 part. At −1 each step removes two levels from each surviving chain. These are chain lengths for doubling on the cokernel, not Jordan blocks of A.

For comparison, on positive-order series (1+F)² preserves the order and is invertible by a convergent series. This distinction matters. The [earlier profiles](../../../frobenius/profiles.md) and signed returns share the actual Frobenius operator in their normalized coordinates. Substituting P in its polynomial is a separate finite experiment. No conjugacy with P is assumed.

## Products in characteristic three

Let the outer and middle doubling cycles have sizes r,u,t. Suppose the first block reads h(i+s j), and the second reads g(j+v k), with signs s,v. The periods divide m=gcd(r,u) and n=gcd(u,t). Put d=gcd(m,n), and fold each list to d by summing entries in each residue class. For w=i−sv k the product block reads

    (u/lcm(m,n)) · Σ_b h_fold(w+s b) g_fold(b).

Indeed two intermediate residues occur together exactly when the congruences for j agree modulo d, and then there are u/lcm(m,n) lifts. This integer multiplicity can vanish in characteristic three. No division by a cycle length in the field is needed.

At 81 the multiplier removes 29 of 125 triples. The remaining direct circular convolutions use 5,558 scalar multiply-accumulates, excluding folding, indexing and output costs. [waves.py](waves.py) compares against dense modular products at widths one through five, including both parenthesizations of a triple product. The count does not predict elapsed time or transformer training performance.

These checks were motivated by a parallel review of residue waves and local Smith exponents. The quotient test here recomputes the lost directions directly from ranks. The exact lesson for Chapter 21 is to specify the coefficient field and the allowed next operations before compressing the state.
