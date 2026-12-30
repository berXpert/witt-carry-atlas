# Local tests through the ordinary threshold

Use the [principal-part notation](README.md) and keep $c\ne0$.
Thus $s=zab$ has depth $3m$, delayed sign $c$ and delayed response $E$.
The target here is **$o(E)\ge9m$**. For actual high status, equality
would additionally require the leading coefficient of $E$ to be
$\sigma$ by the [boundary theorem](../boundarylean/README.md).
All arguments use the growth bounds before a first exceptional zero.

Use $O(r)$ for order at least $rm$ in $t$. Write
$D=a-b(c+U)^2$ and $L=MD+M^2+\rho+O(3)$.
The ordinary update gives the single normalized equation
$$
 E/M^6=U^3+c(L-L^2)+bM^2(c+U)^4+O(3).
 \tag{1}
$$
Here $\rho=0$ modulo $O(3)$ unless $z$ has exactly three
terminal units. In that case, writing $w$ for $z$ stripped of
those units, we use $\rho=A(w)^{27}/M^3$ modulo $O(3)$.
The correction in this section concerns $z$. The final tie $s$
is always ordinary.

## Opposite signs at $3j=7m$

Only $b=-a$ needs a test. In this case $D$ is a unit with
constant coefficient $-a$. Put
$$
 M_0=-\frac{U^3+c\rho}{cD},\qquad
 K=c+b(c+U)^4-cD^2.
$$
Then $o(E)\ge9m$ holds exactly when
$$
 M=M_0-\frac{K M_0^2+cM_0 D\rho}{cD}+O(3).
$$
Indeed (1) reduces to $cD(M-M_0)+KM^2+cMD\rho+O(3)$.
Vanishing below weight three first forces $M-M_0=O(2)$,
so substitution in the last two terms is reversible.
This condition retains the short correction even when it first
enters at weight $3/2$. The earlier linear test on principal parts
uses only weights strictly below that point.

## Equal signs at $2j=5m$

Only $b=a$ needs a test. Here $Y=J/T^5$ has order zero.
Write $y_0$ for its leading coefficient. In this section
$O(T^n)$ means order at least $nm/2$. Set $P=\rho/T^3$.
Substitute $M=\sigma T^2$ and $U=TY$ into (1). Because now
$L=O(T^3)$, the target is equivalent to
$$
 Y^3+\sigma bY+cP
 +T(c+b-\sigma cbY^2)+bcT^2Y=O(T^3).
 \tag{2}
$$
Indeed $L=\sigma bcT^3Y+T^4(1-\sigma bY^2)+\rho+O(T^6)$.
The omitted square first contributes at $T^6$ in (1).
Hence the constant equation is
$$
 (1+\sigma b)y_0+cP(0)=0 .
$$
When the auxiliary power occurs $P(0)\ne0$, forcing
$\sigma b=1$. Without that power the opposite choice $\sigma b=-1$
is necessary.

**Square test when the correction is absent.** With $\sigma b=-1$,
(2) is equivalent to
$$
 Y=y_0(1+T^2)+(b-c)T+O(T^3).
$$
To check existence insert the displayed jet, using $y_0^2=1$.
For uniqueness subtract the equations for two solutions with this
constant term. Their difference factors as their input difference
times a unit with constant $-1$. This argument permits every
intermediate exponent of $t$, even if $T$ is not a uniformizer.
Multiplying by $T^5$ and squaring removes the square root and
both choices of $y_0$. The exact comparison is
$$
 \boxed{(J-\sigma(b-c)M^3)^2
     =\sigma M^5-M^6+O(13/2).}
$$
Conversely, the other square factor has order $5m/2$ after
choosing the matching sign, recovering the unsquared precision.

## A support test when $e(z)>2m$

Here $\tau=0$, $J=H$ and $c=-a$. In either resonance the
input $M$ must itself be a cube on a strict window for the
target to hold. The required exclusive cutoffs are

| $j/m$ | Every exponent of $M$ divisible by three below |
|---|---:|
| $7/3$ | $2m$ |
| $5/2$ | $3m/2$ |

Write $z=viq$, $f=vi$, $N=A(f)$ and $r=m/3$. The
[auxiliary comparison](../converse29/ordinary.md) gives $e(f)=m$
and $d(f)\ge2r$. If $d(f)\ge m$, the growth estimates would give
$e(z)\ge3m$. Otherwise $C(f)=N^3+O(3)$ since the growth scale
$P(f)=2m$. The unit correction has strictly greater order than
$3d(f)$. Consequently $d(f)=j/3$ and $H=N^3+O(3)$ as
$4d(f)>3m$ in both resonances.

Apply the Euler derivative $t\,d/dt$ to (1), preserving every
cutoff and killing cubes. Write $\alpha=\dot M/M$.
We have $\dot H=O(3)$ and hence $\dot U=U\alpha+O(1)$.
Also $\dot\rho=O(3)$ in both auxiliary cases.

* At $7/3$, $\dot L=M(D+O(1/3))\alpha+O(2)$ with $D$ a unit.
  In (1) the last term and its derivative are $O(2)$, while
  $1-2L$ is a unit. Thus $\alpha=O(1)$ is necessary.
* At $5/2$, $D=bcU-bU^2$, so
  $\dot L=M(-bcU+O(1))\alpha+O(2)$.
  The same comparison forces $\alpha=O(1/2)$.

This gives the two strict cube tests. If $v$ ends in a unit,
$d(v)=r$ and
$$
 M=A(v)^3+iA(v)^4+O(3/2).
$$
Indeed $N^2$ has order at least $14r/3$, and the error in $C(v)$
starts at $9r/2$. Differentiating shows **$A(v)$ must be a cube
below $3r/2$** in both cases.

## The $j\ge3m$ case and minimality

The [order comparison](../converse29/ordinary.md) leaves $b=a$
and $z$ without exactly three terminal units. Then (2) still holds,
with $P=0$ to the stated precision and $Y=O(T)$.
For $\tau\ne0$ we have $c=b$ and (2) requires
$Y=\sigma T+O(T^3)$, or $J=M^3+O(4)$.
For $\tau=0$ we have $c=-b$ and need $J=O(4)$.
These conditions are also sufficient for the weak delay threshold.

There is a separate minimality reduction. A first violation of
the **stronger** bound $o(E)<3d(s)$ among ties ending in at least
two units cannot arise from this branch.

* If $z$ is a tie, $j$ already violates that bound at $z$.
* Otherwise write $z=viq$, $f=vi$ as above. We must have
  $d(f)\ge m$, since $d(f)<m$ gives $e(z)=3d(f)<3m$.
  If $v$ ends in zero, write $v=w0$. The auxiliary comparison
  gives $m=3e(w)$ with $e(w)\le d(v)$ and $d(w)\ge e(w)$.
  Thus $d(v)<3e(w)/2$ by the strict zero-rise hypothesis or
  the unequal-order rule, contradicting $d(f)=2d(v)\ge m$.
  The empty $v$ cannot occur. For unit-ending $v$, $m=3d(v)$.
  Therefore $v$ is a tie with cancelling sign $i$ and delayed
  order at least $3d(v)$. It has at least two terminal units
  since $z$ does not end in exactly three.

In particular, if only prior **ordinary** violations are excluded,
one must retain the possibility of $z$ ending in five units and
$v$ in three. An earlier large delay need not be an earlier high stem.

## Failed stronger guess

The [formal examples](formal.py) show that neither resonance can
be discarded from (1) by treating $M,H$ as arbitrary series of
the prescribed orders, even with no auxiliary correction.
For $7/3$ take $a=c=1$, $b=-1$, $U=t$ and solve (1) in $M$
through degree eight. The coefficient of $M$ at the origin is
$-1$, giving a solution starting at $t^3$. For $5/2$ take
$a=b=c=-1$, $M=t^2$, $U=t+t^3$. The checker evaluates the original
pair update in both examples and finds the full required vanishing.
Neither example is claimed to be a Witt word. The unresolved problem
is to restrict these series by their earlier digits.
