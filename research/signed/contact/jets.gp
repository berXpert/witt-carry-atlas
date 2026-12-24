\\ Exact finite jets at exceptional twists. Run from the repository root.
default(recover,0);
[M,phi]=msfromell(ellinit([-1,0]),1);
require(ok,msg)=if(!ok,error(msg));
require(mseval(M,phi,[oo,0])==1/4,"base normalization");
centered(d,n,H)={
  my(D=quaddisc(d),u=select(i->gcd(i,D)==1,[1..D]));
  my(chi=apply(i->kronecker(D,i),u),r=apply(i->i/D,u),b=3^(n+1));
  my(g=1,t=0,v,z,P,B=1,L=1,Y=1+x+O(x^5));
  for(j=0,3^n-1,
    z=g/b;
    v=sum(i=1,#u,chi[i]*mseval(M,phi,[oo,z+r[i]]));
    t+=v*Y^j;
    g=(4*g)%b
  );
  for(i=1,n,
    z=Y^(3^(i-1));
    if((n-i)%2,B*=1+z+z^2,L*=1+z+z^2)
  );
  P=(-1)^(n\2+1)*if(d==D,2,1)*t/B;
  require(polcoef(P,0)==0,"central value");
  z=polcoef(P,1)/polcoef(L,0);
  require(valuation(z,3)>=0,"linear correction");
  P-=z*x*L;
  v=polcoef(P,2);
  [v,polcoef(P,4)-binomial(H/2-1,2)*v]
};
profile(d,k)={
  my(m=3^k,N=if(d%2,32,16)*d^2,g=Mod(4,3*m));
  my(h=select(j->(N*g^j)^2==1,[0..m-1]),p,q);
  require(#h==1,"Fricke shift");
  p=centered(d,2*k+1,h[1]+3/4);
  q=centered(d,2*k,h[1]+1/4);
  print([d,m,lift(Mod(p,m)),lift(Mod(q,m)),lift(Mod(p[2]*q[1]-p[1]*q[2],m))])
};
for(i=1,5,profile([257,323,371,658,731][i],3));
profile(386,4);
profile(890,4);
profile(265,5);
quit
