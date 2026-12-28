default(recover,0);
A(x)=27*x^8-18*x^4+24*x^2-1;
B(x)=243*x^8-648*x^6+54*x^4-1;
scan(X)={
  my(T=sqrtnint(X^8,3));
  forprime(p=T+1,2*T,
    my(R=polrootsmod(A(x),p));
    for(i=1,#R,
      my(r=lift(R[i]),d=subst(deriv(A(x)),x,R[i]));
      my(a=Mod(r-p*lift((A(r)/p)/d),p^2),b=1/(3*a));
      if(A(a)!=0 || B(b)!=0,error("lift"));
      print([X,T,p,lift(a),lift(b)])));
};
for(i=3,6,scan(2^i));
quit
