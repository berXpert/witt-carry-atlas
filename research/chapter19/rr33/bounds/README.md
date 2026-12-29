# RR33 · The compulsory half and the two unshifted experiments

Base `40e9188a5f321f4e6a77f140d7f9ae5a27cd3a9a`. Use the [RR32](../../rr32/README.md)
full child cokernel $M(F)=(C+L)/C$, its representatives and its finite
basis checks. Keep the same 56 histories through $6561+c,10935+c$ and
the [RR29](../../rr29/README.md) minimum lists. The following is a
research argument conditional on those finite data.

Use the polynomial ring $R$ over $\mathbf F_3$ in $Z$ and **both**
raw jets, with $n=37,43$ variables respectively at $c=36,45$. Write
$x=U_{-2187}, w=V_0, a=-U_c$, and let $t_i$ be the $k=2,3$ old trits
$U_{18},v=U_{27}$ and, at 45, $U_{36}$. Complete $Z,a,t_i$ to linear
coordinates by taking as $y_j$ all raw jets outside the paired offsets
$18,27,\ldots,c$ (step nine) and the sums $U_i+V_i$ at those offsets.
There are $n-k-2$ such forms. On each opposite-sign half separately
every $y_j$ is a scalar multiple of x.

## The same quotient at either sign

Restrict to the compulsory half $H$ given by $w=\sigma x$ inside
the opposite-sign chart. Let $P$ denote the resulting module in all
three experiments, including actual 45. In degree one use
$e=xa,f=xa^2$, where a is a scalar on each slice and x can be
read by $V_3+x$. Minimal relations in total degrees two and four are

$$
y_j e=y_j f=Ze=af=ae-Zf=0,\qquad
t_i^3 e=t_i^3 f=0.
$$

Indeed the first two products reduce to multiples of $a,a^2$ on H.
The other linear relations follow by $a^3=a$ and evaluation of Z at
one. The cubic coefficients reduce to $t_i$ as functions, giving
ordinary readings of degree at most four. Since $Z^2 f=Zae=0$,
normal words are $e,f,Zf$ times reduced old trit monomials, with
each exponent at most two. These are precisely the RR32 basis on H
with series $t(2+t)(1+t+t^2)^k$, proving completeness. The linear
relations are independent in the free module. Setting $y_j,a,Z$
to zero leaves distinct monomial vectors for all the remaining
relations and kills every linear relation. Thus all are necessary.

## Extensions at 36 and 45 control

Off H, a vanishes except possibly at six extra opposite-sign points
where $a=A x$ and all old trits except v are fixed multiples of x.
For $A=0$ the same presentation works by RR32. For $A\ne0$ take
$g=a(w-\sigma x)$ in degree one. It vanishes outside the six extras
and equals $\sigma ax$ there. The kernel of restriction has RR32 basis
$g,vg,v^2g$ in successive degrees. We have $Zg=0$ by ordinary degree.
Write $xg=\lambda vg$. Since $x^2g=Z^2g=0$ and $v^2g\ne0$, necessarily
$\lambda=0$. Hence every linear coordinate except v kills g, and
$v^3g=0$ by the kernel dimensions.

The relations on e and f still hold. Indeed if $y_j=\alpha x$ on H
and $y_j=\beta x$ on the extras, the error in replacing $y_je$ by
$\alpha a$ is $(\beta-\alpha)a$ on the extras and zero elsewhere,
a multiple of $xg$. For f the error is $(\beta-\alpha)a^2$ there,
a multiple of $Zg$. All other identities apply unchanged. Consequently

$$
M(F)\simeq P\oplus (\mathbf F_3[v]/(v^3))(-1)
\quad (A\ne0).
$$

The second summand adds $n-1$ linear relations and one with cubic
coefficient, minimal by projection onto g and specialization to v.
The sign changes the chosen lift g but leaves the presentation fixed
over the original ring. The same holds for the extra-point slopes
within each case and the 21 small layouts.

| Experiment | Zero slice | Supports | Degree 2 | Degree 4 |
|---|---:|---:|---:|---:|
| 36 | 38 | 126 | 69 | 4 |
| 36 | 32 | 252 | 105 | 5 |
| 45 control | 74 | 378 | 79 | 6 |
| 45 control | 68 | 756 | 121 | 7 |

No further minimal degrees occur. To replay from this directory with
RR28 cuts, run

```sh
set -o pipefail
python3 -B check.py /tmp/wca-rr28 | diff -u expected.txt -
```

The check tests the half coordinates and normal-word independence,
then reduces the proposed linear relations against child quadratics
on all 1,512 unshifted supports and checks survival of vg exactly
in the split cases. Completeness uses the RR32 basis. The quartic
relations and minimality follow by the argument above.
