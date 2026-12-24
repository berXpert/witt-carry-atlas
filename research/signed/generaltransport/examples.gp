\\ Hesse examples with mixed signs, multiple primes, and an old rank-two curve.
default(recover,0);
need(ok,msg)=if(!ok,error(msg));
curve(a,b,d)=ellinit([-d^2*(b^4+18*a^2*b^2-27*a^4),4*d^3*a*b*(b^4+27*a^4)]);
example(a,b,d,expected)={
  my(E=ellinit([-d^2,0]),H=curve(a,b,d),F=abs(b^4-18*a^2*b^2-27*a^4));
  my(L=select(p->p>3,factor(F)[,1]),N=ellglobalred(E)[1],M=ellglobalred(H)[1]);
  my(shift=0,longest=0);
  need(gcd(a,b)==1 && a%3==0 && gcd(F,d)==1,"pencil");
  need(ellap(E,3)==0 && ellap(H,3)==0 && M==N*prod(i=1,#L,L[i]),"levels");
  need(denominator(H.j)>1,"non-CM");
  for(i=1,matsize(factor(N))[1],my(p=factor(N)[i,1]);need(ellap(E,p)==0 && ellap(H,p)==0,"old bad"));
  print("H ",[a,b,d]," levels ",[N,M]);
  for(i=1,#L,
    my(p=L[i],e=ellap(H,p),g=if(e==1,3^(valuation(p^2-1,3)-1),0));
    need(abs(e)==1 && (ellap(E,p)-(p+1)*e)%3==0,"local eigenvalues");
    need(elllocalred(H,p)[1]==1 && valuation(H.disc,p)==3*valuation(F,p),"multiplicative");
    shift+=g;longest=max(longest,g);
    print("  p, sign, vDisc, old group, shift ", [p,e,valuation(H.disc,p),ellgroup(E,p),g])
  );
  need(shift==expected,"shift");
  print("  sum, max ",[shift,longest])
};
example(129,80,1,730);
example(123,79,1,84);
example(3,14,1,1);
example(21,26,34,11);
H=curve(129,80,1);
P=[-1113168945/49729,146945052779490/11089567];
Q=[572895608558495/491021281,13741497663911203379910/10880540565679];
need(ellisoncurve(H,[P,Q])==[1,1] && ellcard(H,3)==4,"rational points");
need(ellrank(H,0,[P,Q])[2]==2,"rank upper bound");
project(p,sign)={
  my(G=ellinit(H,p),m=ellcard(G),U=ellmul(G,P,m/3),V=ellmul(G,Q,m/3));
  need(H.disc%p && valuation(m,3)==1 && U!=[0] && V==ellmul(G,U,sign),"independence");
  print("  p, order, projected points ",[p,m,lift(U),lift(V)])
};
project(23,-1);
project(71,0);
quit
