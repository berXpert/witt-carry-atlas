# RR27 · Direct rank check and rigidity at equality

Base `245636c3a609d2ac2d89170f5dfbf2c9ab10b749`. Keep the grid fixed
at offset 54, through absolute degrees 6615 and 10989. Assume the
[RR25 carry charts](../../rr25/README.md) and the [RR26 sharp bound](../../rr26/README.md)
at offset 51. This is a finite research argument and calculation.

Write p for the 46 coordinates at 51 and use the two new linear
coordinates $a=-U_{54}-V_{18}+V_6$ and $b=U_{54}+V_{54}+V_{18}-V_6$.
The grid is $G'=G\times\mathbf F_3\times\{0\}$. Write R and R′
for the residual sets at 51 and 54 respectively.

## Direct calculation on two sets

The [checker](check.py) builds R′ from the 720 parents and the RR25
fiber table. It also lifts the [192-site witness W](../../rr26/witness.txt)
to $W'=W\times\mathbf F_3\times\{0\}$ and checks inclusion in R′.
To avoid assuming a product formula it computes both ranks directly
on each lifted set. C is the filtered space of polynomial readings
and K the readings of polynomials vanishing on G′. It uses the
[RR26 grid equations and field operations](../../rr26/review/check.py)
and adds b to the linear grid generators. Indeed one can first set
$b=0$, then reduce a using $a^3=a$. A polynomial vanishing on G′
has each of its three remaining coefficients vanishing on G. This
reduction preserves the total degree bound. Growing the two spaces
by coordinate multiplication from the preceding layer therefore
accounts for all readings and all grid relations.

The [full output](expected.txt) gives the same differences of ranks
on 576 and 2,520 sites, starting at degree zero.

~~~text
1 9 28 56 84 100 97 75 45 20 6 1 0
~~~

At degree twelve K fills both reading spaces, so zero persists.
From this directory use the RR26 offset-51 residual file and run

~~~sh
set -eo pipefail
python3 -B check.py "$residual" ../../rr26/witness.txt | diff -u expected.txt -
~~~

## Every tilted slice must contain at least 192 parents

Suppose $F\subseteq R'$ preserves the full compatibility quotient in
all degrees. Take any linear form L on $y=(p,b)$ and any trit r.
Let S consist of the distinct parents p in the slice $a-L(y)=r$
of F. If a polynomial f in p of degree at most d vanishes on S, then

$$
f(p)\big(1-(a-L(y)-r)^2\big)
$$

vanishes on F. By preservation, its class in the full quotient
vanishes at degree $d+2$. Thus it agrees on R′ with some polynomial
of degree at most $d+2$ vanishing on G′.

Restrict that polynomial to $b=0$ and reduce in a to degree at most
two as above. The coefficient of $a^2$ has degree at most d and
vanishes on G. On W it equals $-f$, since all three a values occur
over every point of W at $b=0$. Thus f has zero class on W and,
by RR26, on R. This proves S preserves the offset-51 quotient.
Consequently $|S|\ge192$. Summing over r proves $|F|\ge576$.

## Averaging rules out partial lines

At equality every slice just considered has exactly 192 sites and
192 distinct parents. Fix $(y_0,a_0)$ in F and let m count the
selected a values over $y_0$. Choose L uniformly from all linear
forms on y and take $r=a_0-L(y_0)$. Only the fixed point contributes
over $y_0$. For every other y the difference $L(y-y_0)$ is uniform,
so each selected site there contributes with probability $1/3$.
The average size of this slice gives

$$
192=1+\frac{576-m}{3},\qquad m=3.
$$

Thus every selected site lies on a complete line in F, with p and b
fixed and a running over all trits. Taking $L=0$ and $r=0$ shows
that different lines have distinct parents. The 192 parents form a
minimum RR26 set. This argument forces b to be constant on each
line and leaves the issue of which b values work across lines open
to a separate calculation.
