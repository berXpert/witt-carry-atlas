\\ Load the definitions before main() in ../atlas/atlas.gp.
default(recover,0);
profile(d)={
  my(delta=quaddisc(d),u=select(t->gcd(t,delta)==1,[1..delta]));
  my(chi=apply(t->kronecker(delta,t),u),a,b);
  require(sum(i=1,#u,chi[i]*mseval(M,phi,[oo,u[i]/delta]))==0,"central zero");
  a=row(d,3,u,chi); b=row(d,4,u,chi);
  my(i=valuation(Mod(1,3)*a,x),j=valuation(Mod(1,3)*b,x));
  require(i>=2 && i<20 && j>=2 && j<60,"unit cutoffs");
  print([d,i,j,lift(Mod(polcoef(a,2),9)),lift(Mod(polcoef(b,2),9)),lift(Mod(polcoef(b,4),9))])
};
{for(d=1001,2000,if(d%3 && issquarefree(d),
 my(r=ellrank(ellinit([-d^2,0])));
 if(r[1]==2 && r[2]==2,profile(d))))}
{for(i=1,2,
 my(d=[1745,1858][i],D=quaddisc(d),u=select(t->gcd(t,D)==1,[1..D]),chi=apply(t->kronecker(D,t),u));
 print([d,lift(Mod(polcoef(row(d,5,u,chi),2),27)),lift(Mod(polcoef(row(d,6,u,chi),2),27))]))}
quit
