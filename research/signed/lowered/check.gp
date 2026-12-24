default(recover,0);
need(ok,msg)=if(!ok,error(msg));
row(M,v,n,mul)=vector(3^n,j,mseval(M,v,[oo,(mul*4^(j-1)%3^(n+1))/3^(n+1)]));
ord(w)=valuation(Mod(1,3)*sum(i=1,#w,w[i]*(1+x)^(i-1)),x);
check()={
  my(E=ellinit([1,-1,0,-41,81]),P=[-4,15],Q=[0,9],N=526);
  need(E.disc==2^2*13^3*263 && ellglobalred(E)[1]==13*N,"level");
  need(ellap(E,3)==0 && ellap(E,2)==-1 && ellap(E,13)==1 && ellap(E,263)==-1,"traces");
  need(ellisoncurve(E,[P,Q])==[1,1] && ellrank(E)[2]==2,"rank");
  for(i=1,2,
    my(p=[37,53][i],F=ellinit(E,p),a=ellcard(F));
    need(valuation(a,3)==1 && vector(2,j,ellmul(F,[P,Q][j],a/3)==[0])==if(i==1,[1,0],[0,1]),"independence"));
  print("Conductor, rank, marked prime, weight ",[13*N,2,13,1]);
  my(M=msinit(N,2,1),D=msdim(M),C=matid(D),G=mscuspidal(M),B=mshecke(M,3,G));
  need(msdim(G)==65 && matdet(B)==-21751296,"cuspidal T3");
  need(!#polrootsratcheck(charpoly(B)),"rational eigensystem");
  print("Level 526 plus cuspidal T3 dimension, determinant, rational roots ",[msdim(G),matdet(B),[]]);
  my(L=matconcat(vector(D,i,mseval(M,C[,i])~)));
  need(denominator(L)==1 && matrank(Mod(L,3))==D,"path lattice");
  forprime(p=2,3,
    my(A=mshecke(M,p)-ellap(E,p));
    need(denominator(A)%3,"integrality");
    C=lift(Mod(C*lift(matker(Mod(A*C,3))),3));
    need(matsize(C)[2]==if(p==2,12,1),"kernel"));
  my(v=C[,1],m,w,scale);
  [m,w]=msfromell(E,1);
  need(content(w)==1,"normalization");
  print("Path evaluations, rank, U2+1 kernel, joint T3 kernel ",[matsize(L)[1],D,12,1]);
  for(n=0,4,
    my(a=row(M,v,n,1),b=row(m,w,n,1),c=a-row(M,v,n,13),t=(3^n-2+(-1)^n)/4);
    if(n==1,scale=Mod(b[1],3)/c[1];need(scale!=0,"unit"));
    need(denominator(b)%3,"row integrality");
    if(n>0,need(Mod(b,3)==scale*c && ord(a)==t+1 && ord(b)==t+2,"orders and transfer"),
        need(ord(a)==+oo && ord(b)==+oo,"augmentation"));
    print("Layer, opposite degree, lowered order, raised order ",[n,t,ord(a),ord(b)]);
    if(n==1||n==2,print("Lower and original rows mod 3 ",[lift(Mod(a,3)),lift(Mod(b,3))]))
  )
};
polrootsratcheck(f)=select(t->poldegree(t)==1,Vec(factor(f)[,1]));
check();
quit
