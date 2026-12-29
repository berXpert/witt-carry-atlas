# RR39 · Pre-census prediction

On the RR25 parent residual put $x=U_{-2187}$ and $v=U_{27}$.
The raw offset-51 multiplier predicts a graph with
$a=U_{57}=U_{51}^2(U_{45}-v)$ and
$b=U_{57}+V_{57}=x(U_{51}+V_{51})v$. Hence $ab=0$.
The grid instead has a free a and zero b.

Let C be parent polynomial readings and K parent grid-vanishing
readings on the residual. Compute the child spaces on the same
parameter boxes. To K in degree d add $aK_{d-1},a^2K_{d-2}$ and
$bC_{d-1},b^2C_{d-2}$. Next add $C_d$ to measure the old image,
then $aC_{d-1},a^2C_{d-2}$ to finish the child. These increments
predict the kernel and cokernel series of parent-to-child transport

$$
L=t^2(1+t)^2(1+t+t^2),\qquad N=t(1+t)(1+t+t^2).
$$

Thus $D_{57}=D_{54}-L+N$. The cubic cost should fall from 56 to
55. The [forecast](forecast.txt) freezes both local dimensions,
joint dimension, defect, loss, gain, product correction and counts.
This uses no transformed offset-57 observations. Graph identities
and counts will be tested separately against the transformed census.
