\\ Cubic anchor and even coefficients through T^10. PARI/GP 2.19.1.
default(recover,0);
[M,phi]=msfromell(ellinit([-1,0]),1);
require(ok,msg)=if(!ok,error(msg));
require(mseval(M,phi,[oo,0])==1/4,"base value");
\\ Correct the linear term as in 14.3 before reading centered coefficients.
layer(d,n,H)={
  my(D=quaddisc(d),u=select(i->gcd(i,D)==1,[1..D]));
  my(chi=apply(i->kronecker(D,i),u),r=apply(i->i/D,u),b=3^(n+1));
  my(g=1,t=0,v,z,P,B=1,L=1,Y=1+x+O(x^11),C=vector(5),row=vector(3));
  require(D==4*d,"twist period");
  for(j=0,3^n-1,
    z=g/b;
    v=sum(i=1,#u,chi[i]*mseval(M,phi,[oo,z+r[i]]));
    if(n==1,row[j+1]=v);
    t+=v*Y^j;
    g=(4*g)%b
  );
  if(n==1,return(row));
  for(i=1,n,
    z=Y^(3^(i-1));
    if((n-i)%2,B*=1+z+z^2,L*=1+z+z^2)
  );
  P=(-1)^(n\2+1)*t/B;
  require(polcoef(P,0)==0,"central value");
  z=polcoef(P,1)/polcoef(L,0);
  require(valuation(z,3)>=0,"linear correction");
  P-=z*x*L;
  for(j=1,5,C[j]=polcoef(P,2*j)-sum(i=1,j-1,C[i]*binomial(H/2-i,2*(j-i))));
  C
};
anchor(d,k)={
  my(m=3^k,N=if(d%2,32,16)*d^2,g=Mod(4,3^7));
  my(h=select(j->(N*g^j)^2==1,[0..728]),H,J,row,tau,z,P,L);
  require(#h==1,"Fricke shift");
  H=h[1]+3/4; J=h[1]+1/4;
  row=layer(d,1,H);
  z=Mod(x,x^2+x+1);
  tau=lift(z^(-lift(Mod(H/2,3)))*subst(Polrev(row),x,z)/27);
  require(poldegree(tau)<=0,"cubic value");
  tau=polcoef(tau,0);
  P=layer(d,2*k+5,H); L=layer(d,2*k,J);
  my(a=lift(Mod(P[1]/9,3*m)),b=lift(Mod(L[1],m)),c=lift(Mod(L[2],m)));
  my(s=lift(Mod(P[3],3*m)),t=lift(Mod(P[4],m)),w=lift(Mod(P[5],m/3)));
  my(v=lift(Mod((a+s-tau)/3-t+3*w,m)),ratio=lift(Mod(a*c/b,m)));
  require(v==lift(Mod(P[2]/9,m)),"quartic prediction");
  my(q=lift(Mod((v-ratio)/b,m)),r=lift(Mod(-q*b/s,m)));
  require(q && s%3 && b%3 && a%3,"root precision");
  require(lift(Mod((t-s*c/b)/b,3))==1,"third coefficient");
  require(lift(Mod(a/s,3))==if(d==386,1,2),"scaled zero class");
  print([d,h[1],row,tau,m,[a,b,c,s,t,w],[v,ratio,q,r]]);
};
anchor(731,1);
anchor(386,2);
quit
