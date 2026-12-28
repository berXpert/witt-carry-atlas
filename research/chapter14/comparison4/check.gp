default(recover,0);
need(ok,msg)=if(!ok,error(msg));
curve(t)={
  my(z=1-3*t*x,f=x^3-12*t*x^2*z+(4+9*t)*x*z^2+(-1+16*t)*z^3,D=polcoef(f,3));
  return(ellminimalmodel(ellinit([0,polcoef(f,2),0,D*polcoef(f,1),D^2*polcoef(f,0)])));
};
row(M,v,n)=vector(3^n,j,mseval(M,v,[oo,(4^(j-1)%3^(n+1))/3^(n+1)]));
ord(w)=valuation(Mod(1,3)*sum(i=1,#w,w[i]*(1+x)^(i-1)),x);
check()={
  my(A=ellinit([4,-1]),E=curve(-2661),P=[1,2],Q=[5,12],L=[479,1966258826891],M,v);
  need(ellisoncurve(A,[P,Q])==[1,1] && A.disc==-4528 && ellglobalred(A)[1]==4528 && ellglobalred(A)[3]==1,"old curve");
  need(Vec(E)[1..5]==[0,0,0,-98820772688347457,6035170327536114367045463],"new curve");
  need(ellglobalred(E)[1]==4528*23*prod(i=1,2,L[i]) && ellrootno(E)==1,"level and sign");
  need(vector(3,i,ellap(A,[2,3,283][i]))==[0,0,-1],"old traces");
  need(vector(6,i,ellap(E,[2,3,23,283,L[1],L[2]][i]))==[0,0,-1,-1,1,1],"new traces");
  need(valuation(E.disc,283)==1 && valuation(E.disc,23)==3 && elllocalred(E,2)[4]==1 && ellglobalred(E)[3]==9,"components");
  for(i=1,2,
    my(p=L[i],F=ellinit(A,p),m=ellcard(F),U=ellmul(F,P,m/3),V=ellmul(F,Q,m/3));
    need(isprime(p) && p%3==2 && valuation(E.disc,p)==3 && elllocalred(E,p)[4]==3,"split mark");
    need(3^(valuation(p^2-1,3)-1)==[1,27][i],"weight");
    need(valuation(m,3)==1 && V!=[0] && U==if(i==1,V,[0]),"independent images");
    print("Prime, group order, scaled P and Q ",[p,m,lift(U),lift(V)]));
  [M,v]=msfromell(A,1);v=2*v;
  need(denominator(mseval(M,v))==1 && mseval(M,v,[oo,13/4528])==-1,"primitive path");
  need(row(M,v,1)==[2,-1,-1] && ord(row(M,v,1))==2,"old upper bound");
  for(n=4,5,
    my(w=row(M,v,n),a=ord(w),b=(3^n-2+(-1)^n)/4,m=3^n);
    for(i=1,3,
      my(p=[23,L[1],L[2]][i],r=0);
      while(r<m && lift(Mod(4,3*m)^r)!=p%(3*m) && lift(Mod(4,3*m)^r)!=(-p)%(3*m),r++);
      need(r<m,"shift");
      w=w-ellap(E,p)*vector(m,j,w[1+(j-1+r)%m]));
    need(a==b+2 && ord(w)==b+30 && ord(w)<2*m/3,"transfer");
    print("Layer, old and raised orders, opposite degree, primitive length ",[n,a,ord(w),b,2*m/3]));
};
check();
quit
