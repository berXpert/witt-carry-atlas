\\ Independently evaluate the large-degree examples with PARI modular symbols.
default(recover,0);
[M,phi]=msfromell(ellinit([-1,0]),1);
require(ok,msg)=if(!ok,error(msg));
require(mseval(M,phi,[oo,0])==1/4,"period");
audit(d,n)={
  my(D=quaddisc(d),b=3^(n+1),w=List(),h=List(),r,sum0=0,a=1);
  for(i=1,D,if(gcd(i,D)==1,listput(w,i/D);listput(h,kronecker(D,i))));
  w=Vec(w);h=Vec(h);
  require(D==4*d && #w==eulerphi(D),"discriminant");
  my(v=vector(3^n,j,r=sum(i=1,#w,h[i]*mseval(M,phi,[oo,a/b+w[i]]));a=(4*a)%b;r));
  require(vecsum(v)==0,"central sum");
  my(B=prod(i=1,n\2,polcyclo(3^(2*i),x)),P=Polrev(v),s=(-1)^(n\2+1));
  require(P%B==0,"opposite factors");
  my(q=Mod(s,3)*subst(P\B,x,1+x));
  if(q==0,return([d,n,poldegree(B),-1,0]));
  my(j=valuation(q,x));
  require(j<3^n-1-poldegree(B),"cutoff");
  [d,n,poldegree(B),j,lift(polcoef(q,j))]
};
for(i=1,5,print(audit([22466,25987,9170,160906,115426][i],3)))
print(audit(115426,5))
quit
