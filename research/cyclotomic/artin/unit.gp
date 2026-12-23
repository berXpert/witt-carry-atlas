vpi(g)={
  my(q=Vecrev(lift(g)));
  if(#q==0,return(+oo));
  vecmin(vector(#q,j,if(q[j],j-1+72*valuation(q[j],3),+oo)))
};
cubic(r)=r^3+6*r^2+9*r+3;
wiles(c)={
  my(E=ellinit([-1156,0]),f=polrecip(subst(elldivpol(E,9)/elldivpol(E,3),x,x^2)));
  my(z=Mod(x,f),g=Polrev(c)+O(x^108),D=deriv(g)*sqrt(1-x^4+O(x^57))/g);
  if(serprec(D,x)<57,error("derivative precision"));
  my(W=Mod(truncate(D),f));
  if(poldegree(f)!=72 || valuation(polcoef(f,0),3)!=1 || poldegree(Mod(1,3)*f)!=72 ||
    valuation(f-polcoef(f,72)*x^72,3)<1 || vpi(subst(deriv(f),x,z))!=135,error("Eisenstein"));
  my(roots=[0],u,T=List());
  for(j=24,80,
    my(nexts=List());
    for(i=1,#roots,for(k=-1,1,
      u=roots[i]+k*z^j;
      if(vpi(cubic(u))>=min(3*(j+1),96+j+1),listput(nexts,u))));
    roots=Vec(nexts);
    if(#roots!=if(j<48,1,3),error("cubic roots at digit ",j," count ",#roots))
  );
  for(i=1,#roots,
    if(vpi(cubic(roots[i]))<177,error("root precision"));
    listput(T,lift(Mod(trace((roots[i]+3/2)*W)/9,3))));
  if(Vec(T)!=[2,2,2],error("trace"));
  print("Artin traces on three conjugates ",Vec(T));
  print("normalized divided pairing square on P mod 3 ",lift(Mod(2*T[1],3)^2/1360^2))
};
\\ PARI/GP 2.19.1. Independent calculation in the good reduction.
J(P,i)=[-P[1],P[2]*i];
prim(E,i,P)={
  if(ellmul(E,P,34)!=[1,0], return(0));
  my(T=ellmul(E,P,4));
  #T==2 && ellmul(E,T,4)!=J(T,i) && ellmul(E,T,-4)!=J(T,i)
};
belongs(a,b)={
  my(n=a^2+b^2);
  if(a%2==0 || b%2 || n%17==0,return(0));
  my(c=if((a+b)%4==1,1,-1));
  c*kronecker(136,n)==1
};
frob(P)=[P[1]^3,P[2]^3];
denom5(P,s,w)={
  my(u=P[1],v=P[2],X=(u+(u^2-1)*s^2+2*v*s*w-u*s^4)/(1-u*s^2)^2);
  my(Y=X^2,Z=Y^2);
  2*Z^3+Z^2*Y+Z+2*Y+1
};
run()={
  setrand(42);
  my(a=ffgen(3^32,'a),i=sqrt(-a^0),E=ellinit([-a^0,0]),n=(3^16-1)/68,P);
  for(j=1,1000,P=ellmul(E,random(E),n);if(prim(E,i,P),break));
  if(!prim(E,i,P),error("primitive 68-torsion"));
  my(B=List(),U=J(P,i));
  for(x=0,67,for(y=0,67,if(belongs(x,y),
     listput(B,elladd(E,ellmul(E,P,x),ellmul(E,U,y))))));
  B=Set(Vec(B));
  if(#B!=512 || Set(apply(frob,B))!=B,error("orbit of S"));
  my(s='s+O('s^108),w=sqrt(1-s^4+Mod(0,3)),A=1,orbs=0);
  for(j=1,#B,
     my(V=B[j],small=1);
     for(k=1,32,V=frob(V);if(setsearch(B,V)<j,small=0;break));
     if(small,
       if(V!=B[j],error("orbit not closed"));
       orbs++;A*=denom5(B[j],s,w)));
  if(orbs!=16,error("orbit sizes"));
  my(F=1);
  for(j=1,32,F*=A;A=Ser(apply(x->x^3,Vec(A)),'s,108));
  F=1/F;
  my(c=apply(v->if(v==0,0,if(v==1,1,if(v==2,2,error("nonrational")))),Vec(F)));
  if(#c!=108 || c[1]!=1 || !c[8],error("precision or orientation"));
  \\ Normalize the remaining choice S vs -S by the odd coefficient at s^7.
  if(c[8]==1,forstep(j=2,#c,2,c[j]=(-c[j])%3));
  print("primitive translates 512, Frobenius orbits ",orbs);
  print("Lambda(s) mod (3,s^108) ",c);
  wiles(c);
};
iferr(run(),ex,print(ex);quit(1));
quit(0);
