default(recover,0);
need(ok,msg)=if(!ok,error(msg));
A(s)=27*s^8-18*s^4+24*s^2-1;
B(s)=243*s^8-648*s^6+54*s^4-1;
curve(a,b)=ellinit([-(b^4+18*a^2*b^2-27*a^4),4*a*b*(b^4+27*a^4)]);
data(s)={
  my(a=4*s^2,b=(1-3*s^2)^2,t=a/b,u=2*s/(1-3*s^2),z=(1+3*s^2)/(1-3*s^2));
  my(D=1-18*t^2-27*t^4,c=3*t+9*t^3);
  my(P=[b^2*c,b^3*D*u],Q=[b^2*(c+D/z^2),2*b^3*D*u/z^3]);
  [a,b,P,Q]
};
identities()={
  my(a,b,P,Q,h,D);
  [a,b,P,Q]=data(x); h=curve(a,b);
  need(ellisoncurve(h,[P,Q])==[1,1],"sections");
  need(ellmul(h,P,3)[1]-P[1]==-8*a*b*(1+(a/b)^2),"triple");
  need(b^4-18*a^2*b^2-27*a^4==A(x)*B(x),"factorization");
  need(h.disc==64*(A(x)*B(x))^3,"discriminant");
  need(polisirreducible(A(x)) && polisirreducible(B(x)),"irreducibility");
  need(abs(polresultant(A(x),B(x)))==2^54*3^24,"coprime");
  for(i=1,2,my(r=polresultant([A(x),B(x)][i],x*(1-9*x^4)));
    need(abs(r)==2^valuation(r,2)*3^valuation(r,3),"denominators"));
  D=(1-3*x^2)^6*(1+3*x^2)^2;
  need(D*(ellsub(h,P,Q)[1]-P[1])==-864*x^6*b^2*A(x)-A(x)*B(x)*D/(b^2*((1+3*x^2)/(1-3*x^2))^2),"difference");
  need(D*(elladd(h,P,Q)[1]-P[1])==32*x^2*b^2*B(x)-A(x)*B(x)*D/(b^2*((1+3*x^2)/(1-3*x^2))^2),"sum");
  print("Two rational sections, irreducible factors and sum/difference identities checked.")
};
example(k,j)={
  my(s=2*3^k*j,a,b,P,Q,h,l=A(s),r=B(s));
  [a,b,P,Q]=data(s); h=curve(a,b);
  need(valuation(s,3)==k && isprime(l) && isprime(r),"prime pattern");
  need(ellap(h,3)==0 && elllocalred(h,2)[1]==5,"base");
  need(ellap(h,l)==1 && ellap(h,r)==1,"split signs");
  need(valuation(l+1,3)==1+2*k && valuation(r+1,3)==3+4*k,"indices");
  my(U=elladd(h,P,Q),V=ellsub(h,P,Q));
  need(valuation(U[1]-P[1],l)==0 && valuation(V[1]-P[1],r)==0,"distinct components");
  need(valuation(U[1]-P[1],r)>0 && valuation(V[1]-P[1],l)>0,"common components");
  print("k, j, s, A, B, signed degree ",[k,j,s,l,r,3^(2*k)+3^(2+4*k)])
};
identities();
example(1,128);
example(2,13);
example(3,52);
example(4,1289);
example(5,425);
example(6,28);
example(10,3011);
quit
