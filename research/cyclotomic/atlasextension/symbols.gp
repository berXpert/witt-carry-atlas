\\ Append to the definitions from signed/atlas/atlas.gp.
default(recover,0);
cubic(d)={
  my(delta=quaddisc(d),u=select(t->gcd(t,delta)==1,[1..delta]));
  my(chi=apply(t->kronecker(delta,t),u),q,b,l,H);
  require(sum(i=1,#u,chi[i]*mseval(M,phi,[oo,u[i]/delta]))==0,"central zero");
  H=vector(2,j,
    q=row(d,j+2,u,chi);
    require(valuation(polcoef(q,2),3)>=2,"quadratic divisibility");
    l=polcoef(q,1);
    b=polcoef(q,3)-if(j==1,l/3,0);
    [valuation(Mod(1,3)*q,x),lift(Mod(l,27)),lift(Mod(polcoef(q,2),9)),lift(Mod(polcoef(q,3),9)),lift(Mod(b,9))]
  );
  print([d,H[1],H[2]])
};
for(i=1,6,cubic([2605,2774,3502,4199,4669,4895][i]));
quit
