\\ Higher precision comparison via PARI's overconvergent moments and rational heights.
default(recover,0);
require(ok,msg)=if(!ok,error(msg));
[M,phi]=msfromell(ellinit([-1,0]),1);
require(mseval(M,phi,[oo,0])==1/4,"base value");
res(z,k)={
  require(valuation(z,3)>=0 && padicprec(z,3)>=k,"precision");
  lift(z)%3^k
};
logs(k,n)=prod(j=1,n,if(j%2==k,(1+sum(t=1,2,sum(l=0,8,binomial(t*3^(j-1),l)*x^l)))/3+O(x^9),1));
center(S,L,H,scale)={
  my(B,C=vector(5),h=res(H,15));
  require(serprec(S,variable(S))>10,"short input");
  for(j=0,1,require(valuation(polcoef(S,j),3)>=12,"lower coefficients"));
  B=3*scale*sum(j=0,8,polcoef(S,j+2)*x^j)/L;
  for(j=1,5,
    C[j]=polcoef(B,2*j-2)-sum(i=1,j-1,C[i]*binomial(h/2-i,2*(j-i)))
  );
  C
};
compare(d,P,n,mp)={
  my(E=ellinit([-d^2,0]),N=ellglobalred(E),D=quaddisc(d),e=kronecker(D,3));
  my(g=log(4+O(3^n)),h=-log(N[1]+O(3^n))/g,H=[h+3/4,h+1/4]);
  my(R,S,U,V,k,F,u,v,p,q,l,r,s);
  require(ellisoncurve(E,P)==[1,1] && D==4*d,"points and twist");
  R=([2,6;2,-2]*ellpadicregulator(E,3,n,P)~/g^2)~;
  S=mspadicseries(mspadicmoments(mp,phi,D));
  U=center(S[1],logs(0,n),H[1],1/2);
  V=center(S[2],logs(1,n),H[2],-e/2);
  k=2*N[3]/elltors(E)[1]^2;
  require(valuation([U[1],V[1]]-k*R,3)>=11,"leading comparison");
  F=Polrev(U)/ (Polrev(V)+O(x^5));
  u=U[2]/9; v=V[2]*U[1]/(9*V[1]);
  p=V[2]*R[1]/(9*R[2]);
  require(res(p,9)==res(v,9),"height ratio");
  q=res(polcoef(F,1)/9,5);
  l=sum(j=2,4,res(polcoef(F,j),5-2*(j-2))*9^(j-2)*x^(j-1));
  require(polcoef(l,1)%3,"second derivative");
  r=select(i->(q+subst(l,x,i))%243==0,[0..242]);
  s=select(i->(q+subst(l+x*deriv(l),x,i))%243==0,[0..242]);
  require(#r==1 && #s==1,"roots");
  [d,k,res(u,9),res(v,9),res(u/v,9),res(u-v,9),q,Vec(l),r[1],s[1]]
};
run(n)={
  my(mp=mspadicinit(M,3,n,1));
  [compare(386,[[-98,3696],[-1245456/5329,1826992440/389017]],n,mp),compare(731,[[25857/16,3708159/64],[48841/64,3099525/512]],n,mp)]
};
a=run(19);
b=run(23);
require(a==b,"precision replay");
for(i=1,#a,print(a[i]));
quit
