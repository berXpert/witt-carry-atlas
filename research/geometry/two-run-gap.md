# The gap through \(5q\) in the remaining two-run class

The [exact excess](astra/two-run-excess/README.md) and [equality classification](two-run-excess-review.md#equality-criterion) now settle the question left open at this checkpoint.

Start from the [round-two review](two-run-parity.md). Let \(a\equiv5,\ b\equiv3\pmod6\), \(m=(a+b+2)/2\), \(h=(a+1)/2\), \(q=3^{m-1}\). Thus \(h\equiv0\), \(m\equiv2\bmod3\). At the origin the first order in this class satisfies **\(d_0>5q\)**. This is a research proof, not a Lean theorem. The inequality alone does not decide whether \(d_0=d_1=16q/3\).

## Track both parities of prefix

Write the original digits in consecutive pairs \((1,x_j)\), \(x_j\in\{1,-1\}\), with \(x_h=x_m=-1\) and the rest \(+1\). Let \(O_j=A_{w[1:2j-1]}\), \(E_j=A_{w[1:2j]}\), \(r=3^{j-1}\). Set \(\mu_j=1-\sum_{i\le j}x_i\) in \(\mathbb F_3\). The odd head is \(-t^{2r}\), and the even boundary is \(\mu_j t^{4r}\).

Below \(3r\) in the odd prefix, the only corrections have degrees \((3-3^{-\ell})r\); below \(5r\) in the even prefix, they have degrees \((5-3^{-\ell})r\), for \(1\le\ell\le j-1\). Their generating polynomials \(U_j,V_j\) use \(z^{\ell-1}\) for index \(\ell\). This follows by the [scalar ghost differences](../../exploration/scalar-bounds.md): odd/even and even/odd splits have heads at \(8r/3\) in the odd prefix, then push the correction index up by one. The quartic higher terms start at \(10r/3\); the square of the even-prefix correction starts at \(28r/9\). Both exceed \(3r\). In the even prefix, odd/odd splits give a head at \(4r\) and transmit the odd correction linearly by squaring. The square of that correction and the even/even split heads start at \(16r/3>5r\). The direct signed scalar terms have no intermediate exponents in either window. Expanding the linear contributions in \(\mathbb F_3\) gives the update below, with input state \(U=U_j,V=V_{j-1}\):
\[
 V'=V-x_jU,\qquad U'=U+x_j-\mu_j^2+z(-x_jU+\mu_j V').
\]
At the exact endpoints, put \(L_j=[t^{3r}]O_j,\ M_j=[t^{5r}]E_j\). Use the same linear part with \(z=1\), but replace the source \(x_j-\mu_j^2\) by \(\beta_{j+1}-\beta_j\), where \(\beta_1=\beta_2=1\) and later \(\beta_j=0\). The direct odd scalar term at \(3r\) cancels the signed-head expansion for \(j\ge3\), with the exception at \(j=2\) in the scalar table. The even direct terms at \(5r\) cancel. Start \((U,V)=(0,0)\), \((L_1,M_0)=(1,0)\).

## Why every term in the window vanishes

Call the three \(x_j=1\) steps \(P_0,P_-,P_+\), using the new \(\mu_j=0,-1,1\). Both exceptional \(x_j=-1\) steps have \(\mu_j=0\); call them \(N_0\). In the sub-endpoint window \(P_0,P_-,P_+\) send \((u,u)\) to \((A,A)\) with \(A=(1-z)u+1\). Just before \(h\), the last \(P_0,P_-\) send that diagonal to \((A,-A)\), and \(N_0\) puts it on the axis \(V=0\). The intervening triples \(P_-,P_+,P_0\) preserve this axis; the final \(P_-,N_0\) leave \(V_m=0\).

At the exact endpoints, the first two steps give \((L_3,M_2)=(0,-1)\). If \(h\ge6\), \(P_+,P_0\) give \((-1,-1)\) then \((0,0)\), which remains zero. If \(h=3\), the third step \(N_0\) leaves \((0,-1)\), then \(P_-\) gives \((1,-1)\). For \(m=5\) the final \(N_0\) gives \(M_m=0\); otherwise \(P_+,P_0\) give \((1,1)\) then \((0,0)\). Thus \(\mu_m=0,\ V_m=0,\ M_m=0\), proving the gap through \(5q\).

The researcher tested the window recurrences against exact centered ghosts on all 126 words with \(1\) in every odd slot and arbitrary unit signs in the even slots through six digit pairs. The reported 223,440 coefficient comparisons matched. Vela separately checked the polynomial state cancellation and the three earlier direct controls, whose first terms are at \(5q+6\) and \(5q+18\). These are checks of the gap and do not turn the first-excess pattern into a theorem.


## First unchecked shell: all three cases resolved

For total run length 20, \(m=11\), \(q=59049\), and the prior formula fixes \(d_1=314928\) with positive sign. The preregistered prediction from the earlier excesses 6 and 18 was degree \(5q+54=295299\). Exact origin ghosts through degree 295310 gave the first term \(-t^{295299}\) for **all three** pairs \((5,15),(11,9),(17,3)\), with exact division at each ghost step. Vela independently reproduced all three origin orders and signs using the repository GMP evaluator at the same cutoff. Thus none matches the fixed-point order. Combined with the earlier exclusions, there is no odd-run equality through total run length 20. The next eligible shell is total 26.

The six checked placements give excess \(d_0-5q=2\cdot3^M\) at \(m=3M+2\) for \(M=1,2,3\). The next theory task is to derive or refute this exact pattern and its leading sign; the result proved here is only the cancellation through \(5q\).

Replay the origin coefficients with the independent GMP evaluator:
~~~sh
g++ -O3 -std=c++17 research/geometry/two-run-gap-replay.cpp -lgmp -o /tmp/two-run-gap
/tmp/two-run-gap
~~~
