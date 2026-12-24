\\ Recompute just the low signed quotient coefficients used by Signed.lean.
[M,phi]=msfromell(ellinit([-1,0]),1);
need(ok,msg)=if(!ok,error(msg));
need(mseval(M,phi,[oo,0])==1/4,"period");
slice(d,n)={
  my(D=quaddisc(d), b=3^(n+1), g=Mod(4,b), U=select(u->gcd(u,D)==1,[1..D]));
  my(chi=apply(u->kronecker(D,u),U), J=vector(3^n,j,lift(g^(j-1))/b));
  my(V=vector(3^n,j,sum(i=1,#U,chi[i]*mseval(M,phi,[oo,J[j]+U[i]/D]))*if(d==D,2,1)));
  my(B=prod(i=1,n-1,if((i+n)%2,polcyclo(3^i,x),1)), W=Polrev(V), q);
  need(subst(W,x,1)==0 && W%B==0,"division");
  q=(-1)^(n\2+1)*subst(W\B,x,1+x);
  need(valuation(content(q),3)>=0,"3-integrality");
  if(n<4,return(vector(if(n==3,9,5),j,lift(Mod(polcoef(q,j-1),3)))));
  vector(3,j,lift(Mod(polcoef(q,j+1),if(n==5 && j==1,27,9))))
};
tailD(n)={
  my(q=prod(i=1,n,if((i+n)%2,1,polcyclo(3^i,1+x))));
  vector(4,i,polcoef(q,i-1))
};
need(tailD(4)==[9,270,6129,100746],"layer four");
need(tailD(5)==[27,2457,170352,8660925],"layer five");
audit(d)={
  my(N=ellglobalred(ellinit([-d^2,0]))[1],h=-1);
  for(i=0,8,if((Mod(4,27)^i*N)^2==1,h=i));
  need(h>=0,"conductor");
  print([d,h,slice(d,3),slice(d,2),slice(d,5),slice(d,4)])
};
for(i=1,4,audit([299,154,257,323][i]));
