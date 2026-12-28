default(recover,0);
need(ok,msg)=if(!ok,error(msg));
curve(t)={
  my(z=1-3*t*x,f=x^3-12*t*x^2*z+(4+9*t)*x*z^2+(-1+16*t)*z^3,D=polcoef(f,3));
  return(ellminimalmodel(ellinit([0,polcoef(f,2),0,D*polcoef(f,1),D^2*polcoef(f,0)])));
};
row(M,v,n)=vector(3^n,j,mseval(M,v,[oo,(4^(j-1)%3^(n+1))/3^(n+1)]));
ord(w)=valuation(Mod(1,3)*sum(i=1,#w,w[i]*(1+x)^(i-1)),x);
checkcase(k,M,v)={
  my(t=[75/47,-171/70][k],A=ellinit([4,-1]),E=curve(t),G=ellglobalred(E));
  my(L=[[11,301643],[204443,242633]][k],J=if(k==1,concat(L,[3203]),L));
  need(Vec(E)[1..5]==[[0,0,0,-70065447101,6194790596330771],[0,0,0,-1651897538531,113013317283132770]][k],"model");
  need(G[1]==4528*prod(i=1,#J,J[i]) && ellrootno(E)==1,"level and sign");
  need(vector(3,i,ellap(E,[2,3,283][i]))==[0,0,-1] && valuation(E.disc,283)==1,"retained types");
  need(elllocalred(E,2)[4]==k && G[3]==9*k,"Tamagawa product");
  print("Parameter and conductor ",[t,G[1]]);
  for(i=1,#J,
    my(p=J[i]);
    need(isprime(p) && valuation(E.disc,p)==3 && ellap(E,p)==if(i<=2,1,-1),"new primes");
    if(i>2,next);
    my(F=ellinit(A,p),m=ellcard(F),U=ellmul(F,[1,2],m/3),V=ellmul(F,[5,12],m/3));
    need(p%3==2 && valuation(m,3)==k && elllocalred(E,p)[4]==3,"cyclic local test");
    need(3^(valuation(p^2-1,3)-1)==[[1,27],[27,1]][k][i],"weight");
    need(U!=[0] && V==if(k==1,U,[0]),"rank one");
    print("Prime, old group order, scaled old points ",[p,m,lift(U),lift(V)]));
  for(n=4,5,
    my(w=row(M,v,n),a=ord(w),b=(3^n-2+(-1)^n)/4,m=3^n);
    for(i=1,#J,
      my(p=J[i],r=0);
      while(r<m && lift(Mod(4,3*m)^r)!=p%(3*m) && lift(Mod(4,3*m)^r)!=(-p)%(3*m),r++);
      need(r<m,"shift");
      w=w-ellap(E,p)*vector(m,j,w[1+(j-1+r)%m]));
    need(a==b+2 && ord(w)==b+30 && ord(w)<2*m/3,"transfer");
    print("Layer, old and raised orders, signed degree ",[n,a,ord(w),ord(w)-b]));
  if(k==1,
    setrand(1);
    my(bounds=ellrank(E));
    need(bounds[1..2]==[0,0],"2-descent");
    print("PARI rank bounds ",bounds[1..2]);
    return());
  my(R=[-117921124470871684793368410818/462750252256211701646929,226432523555472207439529110762001650167596576/314789324945358076583187561309664217]);
  my(S=[987039031/169,-30258817235590/2197]);
  need(ellisoncurve(E,[R,S])==[1,1],"rational points");
  need(ellmul(E,S,3)==[371576513139991/294019609,1055312917034055794570/5041554235523],"division");
  for(i=1,2,
    my(p=L[i],q=[11,23][i],F=ellinit(E,q),m=ellcard(F),U=ellmul(F,R,m/3),V=ellmul(F,S,m/3));
    need(valuation(R[2],p)==0 && valuation(S[2],p)>0 && valuation(3*S[1]^2+E.a4,p)>0,"smooth and nodal");
    need(valuation(m,3)==1 && U!=[0] && V==if(i==1,U,ellneg(F,U)),"independence");
    print("Probe, new group order, scaled new points ",[q,m,lift(U),lift(V)]));
};
check()={
  my(A=ellinit([4,-1]),M,v);
  [M,v]=msfromell(A,1);v=2*v;
  need(denominator(mseval(M,v))==1 && mseval(M,v,[oo,13/4528])==-1,"primitive path");
  need(row(M,v,1)==[2,-1,-1] && ord(row(M,v,1))==2,"old upper bound");
  for(k=1,2,checkcase(k,M,v));
};
check();
quit
