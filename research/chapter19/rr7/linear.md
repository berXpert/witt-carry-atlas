# Three adaptive linear measurements, five fixed

[Replay](linear.py) · [Output](linear.txt) · [RR6 support and shifts](../rr6/decoder/README.md)

Work at the RR6 joint cut through $(6588,10962)$, with silence
promised but **no signs supplied**. A measurement is any ternary
linear form in these two jets. The target is the depth and the
coefficient in the observed parameter. These costs concern the
combined target. They do not give lower bounds for depth alone.

## Adaptive upper bound

Write $U=A(f)$ and $V=B(f)$, with $e$ the leading coefficient of f.
Ask for $p=U_{6534}+V_{10935}$.

* If $p=0$, ask for $U_{5832}$ and $U_{6480}$. A nonzero first
  answer gives $(32808,1)$, a nonzero second gives $(32814,1)$,
  and two zeros give $(32805,1)$.
* If $p\ne0$, ask for $q=V_{10908}+U_{6561}$. If q vanishes, return
  $(32805,-1)$. Otherwise ask for $D=V_{10962}-pq U_{6588}$.
  Return $(32832,pD)$ when D is nonzero and $(32856,-pq)$ otherwise.

Indeed on both special types p vanishes and exactly one of the
two designated sparse slots is nonzero. On the odd type
$p=x+e$ and $q=s(1-xe)$. Thus p vanishes when the observed trit
$-xe$ equals 1, and q vanishes in the other case. On the remaining
32 histories $(p,q)=(x,s)$, so the third query is RR6's joint
correction. The [RR6 shift proof](../rr6/decoder/README.md) applies
to arbitrary common substitutions.

## A four-dimensional restriction

Use coordinates $(x,s,u,v)$ with $u=U_{6588}$ and $v=V_{10962}$.
All 36 choices with nonzero x and s occur on the 32 deep histories
after varying the parameter. Every other slot is zero or a fixed
linear function of x and s by the RR6 support table. The target is
$$
(32832,xv-su)\quad\text{if } xv-su\ne0,
\qquad (32856,-xs)\quad\text{otherwise}.
$$
The replay checks the following two small finite facts on these
36 points.

1. For each of the 81 possible first linear forms, at least one
   answer leaves a fiber on which none of the 81 possible second
   forms determines the target. This excludes two adaptive queries.
2. Every nonzero vector among the 80 possibilities occurs as a
   difference of points with distinct targets. Thus any successful
   fixed linear map must be injective on the four-dimensional span.

## Why four fixed readings still fail

Suppose four fixed readings suffice. Invert their restriction to the
span above, using this invertible change of output coordinates on all
inputs. The deep points now occupy **every** $(u,v)$ over each of the
four sites $(x,s)$ with both entries nonzero.

On the odd histories with $x=s$, the only additional coordinates
are $(U_{6561},V_{10935})=(-e,e)$. Thus their output sites are
$(x+ce,x+de)$ for fixed c and d. Neither choice $e=\pm x$ may land
in an occupied site. This forces $\{c,d\}=\{1,-1\}$. As x and e
vary, all four nonzero axis sites are used. For each fixed x and e,
the replay exhibits six $(u,v)$ pairs filling two lines parallel to
$(1,1)$. The output in the last two coordinates is translated by
a constant for this x and e, so only one parallel line remains at
each such site.

Finally take the [RR6 special witnesses](../rr6/costs.txt). Each
gives a line on which only $(u,v)$ varies, in direction $(1,-1)$
at 32808 and $(0,1)$ at 32814. Their output directions are unchanged.
Neither fits in a remaining diagonal line. Thus both must use the
site $(0,0)$, where these two nonparallel lines intersect. Their
depths differ, a contradiction.

Five fixed raw readings [already suffice](../rr6/decoder/README.md).
This refutes the four-reading forecast. Only the upper bounds use
the general substitution law. For the lower bounds the replay takes
the 54 RR6 substitutions per history as actual witnesses.
