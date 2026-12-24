\\ Append to the definitions from signed/atlas/atlas.gp.
default(recover,0);
analytic(d,n)={
  my(delta=quaddisc(d),e=kronecker(delta,3),w=if(delta==d,1,2));
  my(mp=mspadicinit(M,3,n,1),S=mspadicseries(mspadicmoments(mp,phi,delta)),A);
  for(i=1,2,for(j=0,1,require(valuation(polcoef(S[i],j),3)>=8,"lower jets")));
  A=[3*polcoef(S[1],2),-3*e*polcoef(S[2],2)]/w;
  require(valuation(A,3)>=0 && padicprec(A,3)>=6,"precision");
  apply(z->lift(z)%729,A)
};
sample2(d)={
  my(delta=quaddisc(d),u=select(t->gcd(t,delta)==1,[1..delta]));
  my(chi=apply(t->kronecker(delta,t),u),a=analytic(d,14),q,b);
  require(a==analytic(d,17),"analytic agreement");
  require(sum(i=1,#u,chi[i]*mseval(M,phi,[oo,u[i]/delta]))==0,"central zero");
  b=vector(2,j,q=row(d,j+2,u,chi);[valuation(Mod(1,3)*q,x),lift(Mod(polcoef(q,2),9))]);
  require(vector(2,j,a[j]%9)==vector(2,j,b[j][2]),"layer agreement");
  print([d,a,b])
};
sample2(2329);
sample2(3026);
quit
