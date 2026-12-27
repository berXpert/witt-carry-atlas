# 18.5 · Before extending the scan

Base `92ef1aaefcf28d789741f2bdb8f623becc19fad2`. Keep the safe
unit-ending $u$ of [§3](../../arithmetic/astra/normalized-excess/README.md),
$v=ui$, $w=v00cc$ with $d(u)=4s,e(u)=8s,d(v)=13s$.
Use the matching sign for each $c$. Put $P=N(A(u))$, $Q=N(A(v))$
after stripping the leading monomial including its sign,
$R=P^{13}/Q^4$, and $\delta=\operatorname{lc}(A(v))/\operatorname{lc}(A(u))$.
The §3 comparison modulo $t^{s+1}$ reduces, up to a unit, to
$R^6(1+\delta t^s)^{26}-1$. Thus for $s=3q$ the only way to
exceed $s$ is $R=1-\delta t^q$ through $q$. Equivalently
$Q^4-P^{13}$ must start with $\delta t^q$.

I predict $J\le s$ on this entrance, with equality on the basic
opening families. I will test that exact collision criterion first,
including every small $s$ accessible through the archived depth
graph and selected larger openings. Failure of the prediction
requires checking the signed residual on the final words.
