default(recover,0);
need(ok,msg)=if(!ok,error(msg));
A(x)=27*x^8-18*x^4+24*x^2-1;
B(x)=243*x^8-648*x^6+54*x^4-1;
need(polisirreducible(A(x)) && polisirreducible(B(x)),"irreducible");
need(B(x)==-243*x^8*A(1/(3*x)),"reciprocity");
events(X)={
  my(T=sqrtnint(X^8,3),out=[List(),List()]);
  need(T>14*X,"unique numerator");
  forprime(p=T+1,2*T,
    my(R=polrootsmod(A(x),p));
    for(i=1,#R,for(b=1,2,
      my(r=if(b==1,R[i],1/(3*R[i])),f=if(b==1,A(x),B(x)));
      my(d=lift(subst(deriv(f),x,r)));
      need(subst(f,x,r)==0 && d,"simple");
      for(n=X+1,2*X,
        my(m=lift(n*r));
        if(m<=13*X || m>14*X || gcd(m,n)!=1,next);
        my(N=n^8*subst(f,x,m/n),c=lift(Mod(N/p,p)),s=lift(Mod(n,p)^(-7)));
        need((n^8*subst(f,x,(m+p*s)/n)-N-p*d)%p^2==0,"Taylor");
        listput(out[b],[m,n,p,c,d])))));
  for(b=1,2,print([X,T,b,Vec(out[b])]))
};
for(i=4,7,events(2^i));
quit
