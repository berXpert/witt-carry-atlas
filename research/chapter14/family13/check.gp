default(recover,0);
need(ok,msg)=if(!ok,error(msg));
A(x)=27*x^8-18*x^4+24*x^2-1;
B(x)=243*x^8-648*x^6+54*x^4-1;
localcounts(N)={
  my(k=0,tot=0);
  forprime(b=5,N,
    my(A1=vector(b+1,i,kronecker(if(i>b,27,A(i-1)),b)),B1=vector(b+1,i,kronecker(if(i>b,243,B(i-1)),b)));
    for(j=1,3,
      my(V=[A1,B1,vector(b+1,i,A1[i]*B1[i])][j],d=if(j==3,16,8));
      need((sum(i=1,b,V[i]))^2<=b*(d-1)^2,"affine character sum");
      need(sum(i=1,b+1,V[i]==0)<=d,"roots"));
    forstep(u=-1,1,2,forstep(v=-1,1,2,
      my(c=sum(i=1,b+1,(u*A1[i]>=0)*(v*B1[i]>=0)));
      need((max(0,4*c-b-4-64))^2<=29^2*b,"joint classes");
      tot+=c));
    k++);
  print("primes, joint classes with signs ",[k,tot])
};
localcounts(997);
controls(X)={
  my(C=vector(2),seen=Map(),J=0);
  for(j=1,2,
    my(f=if(j==1,A(x),B(x)));
    forprime(p=X+1,4*X,
      my(R=polrootsmod(f,p));
      for(i=1,#R,
        my(a=lift(R[i]));
        a=lift(Mod(a-p*lift(Mod(subst(f,x,a)/p,p)/subst(deriv(f),x,R[i])),p^2));
        need(subst(f,x,a)%p^2==0,"lift");
        for(n=1,X\6,
          my(m=a*n%p^2);
          if(m> X || m<6*n || m%6 || gcd(m,n)>1,next);
          my(v=n^8*subst(f,x,m/n),w=v/p^2);
          if(w<=X^2 || w%p==0,next);
          need(gcd(n,w*p)==1 && gcd(w,p)==1,"slope units");
          forprime(b=5,43,if(w%b,need(kronecker(w*v,b)>=0,"twist sign")));
          if(mapisdefined(seen,[m,n]),J++);
          mapput(seen,[m,n],j);
          if(!C[j],print("first hit ",[X,j,m,n,p,w]));
          C[j]++))));
  print("height, A and B doubles, further hits ",[X,C,J])
};
for(i=1,3,controls(1000*i));
quit
