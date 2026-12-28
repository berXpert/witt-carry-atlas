default(recover,0);
need(ok,msg)=if(!ok,error(msg));
curve(t)={
  my(z=1-3*t*x,f=x^3-12*t*x^2*z+(4+9*t)*x*z^2+(-1+16*t)*z^3,D=polcoef(f,3));
  return(ellminimalmodel(ellinit([0,polcoef(f,2),0,D*polcoef(f,1),D^2*polcoef(f,0)])));
};
row(M,v,n)=vector(3^n,j,mseval(M,v,[oo,(4^(j-1)%3^(n+1))/3^(n+1)]));
ord(w)=valuation(Mod(1,3)*sum(i=1,#w,w[i]*(1+x)^(i-1)),x);
R2=[[-627337429073/3545689, 546931313896434886/6676532387], [-19478002361/151321, 5178984055428202/58863869]];
R4=[[-52639147770047/191844, 1872652765116322006505/84027672], [408147712553051481361/1963039177225, 9995523912875185384829910485984/2750384745622289125], [699303584078267389369/181932106225, 17852441982576258842551689133472/77600410928680375], [567581196437169141546610/457944206936161, 279036166847827013363760540137697538/9799837047021485956591]];
checkcase(k,M,v,C,R)={
  my(t=[69/38,4815/176][k],A=ellinit([4,-1]),E=curve(t),G=ellglobalred(E));
  my(q=[2477219,24621959][k],J=if(k==1,[401,q],[401,q,1456121]));
  need(Vec(E)[1..5]==[[0,0,0,-49276772387,3530736109542818],[0,0,0,-1063878993253486451,225417278925296530972253234]][k],"model");
  need(G[1]==4528*prod(i=1,#J,J[i]) && ellrootno(E)==1,"level and sign");
  need(vector(3,i,ellap(E,[2,3,283][i]))==[0,0,-1] && valuation(E.disc,283)==1,"retained types");
  need(elllocalred(E,2)[4]==2*k && G[3]==18*k,"Tamagawa product");
  print("Parameter and conductor ",[t,G[1]]);
  for(i=1,#J,
    my(p=J[i]);
    need(isprime(p) && valuation(E.disc,p)==3 && ellap(E,p)==if(i<=2,1,-1),"new primes");
    if(i>2,next);
    my(F=ellinit(A,p),m=ellcard(F));
    need(p%3==2 && m%3==0 && elllocalred(E,p)[4]==3,"cyclic local test");
    need(valuation(p^2-1,3)==1,"weight");
    need(ellmul(F,[1,2],m/3)==[0] && ellmul(F,[5,12],m/3)==[0],"zero projections");
    print("Prime and old group order ",[p,m]));
  my(B=ellinit(C,q),bq=ellcard(B),Z=ellmul(B,R,bq/3));
  need(C.disc%q && bq%3==0 && (Z==[0])==(k==2),"off-diagonal test");
  print("Auxiliary order and scaled image ",[bq,lift(Z)]);
  for(n=3,4,
    my(w=row(M,v,n),a=ord(w),b=(3^n-2+(-1)^n)/4,m=3^n);
    for(i=1,#J,
      my(p=J[i],r=0);
      while(r<m && lift(Mod(4,3*m)^r)!=p%(3*m) && lift(Mod(4,3*m)^r)!=(-p)%(3*m),r++);
      need(r<m,"shift");
      w=w-ellap(E,p)*vector(m,j,w[1+(j-1+r)%m]));
    need(a==b+2 && ord(w)==b+4 && ord(w)<2*m/3,"transfer");
    print("Layer, old and raised orders, signed degree ",[n,a,ord(w),ord(w)-b]));
  my(V=[R2,R4][k],L=[[53,59],[67,109,131,251]][k],H=matrix(#V,#V));
  need(ellcard(ellinit(E,7))%2 && E.disc%7,"no rational 2-torsion");
  need(ellisoncurve(E,V)==vector(#V,j,1),"rational points");
  for(i=1,#L,
    my(p=L[i],F=ellinit(E,p),m=ellcard(F));
    need(E.disc%p && denominator(V)%p && valuation(m,2)==1,"probe");
    for(j=1,#V,H[i,j]=(ellmul(F,V[j],m/2)!=[0])));
  need(matdet(H)%2,"independent points");
  print("Good probes and mod-2 images ",[L,H]);
};
check()={
  my(A=ellinit([4,-1]),M,v,C=curve(-75/11),R=[753886,619923143]);
  need(Vec(C)[1..5]==[0,0,0,-61559055161,2246552162633639] && ellisoncurve(C,R),"auxiliary point");
  need(C.disc%3 && ellap(C,3)==0 && ellglobalred(C)[3]==3,"auxiliary Tamagawa product");
  need(valuation(C.disc,401)==3 && ellap(C,401)==1 && elllocalred(C,401)[4]==3,"auxiliary split mark");
  need(R[2]%401==0 && (3*R[1]^2+C.a4)%401==0,"node at 401");
  [M,v]=msfromell(A,1);v=2*v;
  need(denominator(mseval(M,v))==1 && mseval(M,v,[oo,13/4528])==-1,"primitive path");
  need(row(M,v,1)==[2,-1,-1] && ord(row(M,v,1))==2,"old upper bound");
  for(k=1,2,checkcase(k,M,v,C,R));
};
check();
quit
