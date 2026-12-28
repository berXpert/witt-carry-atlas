default(recover,0);
need(ok,msg)=if(!ok,error(msg));
row(M,v,n)=vector(3^n,j,mseval(M,v,[oo,(4^(j-1)%3^(n+1))/3^(n+1)]));
check()={
  my(E=ellinit([0,0,0,-22,-189]),G=ellglobalred(E),P=[11,30],A=ellinit(E,11),M,v,w,f);
  need(E.disc==-2^4*5^6*59 && G[1]==4720 && G[2][1]==1,"minimal model");
  need(vector(3,i,[G[4][i,1],G[5][i][2],G[5][i][4]])==[[2,2,1],[5,10,6],[59,5,1]],"local data");
  need(vector(4,i,ellap(E,[2,3,5,59][i]))==[0,0,1,1] && ellrootno(E)==-1,"traces and sign");
  need(ellisoncurve(E,P) && (3*P[1]^2-22)%5==1,"smooth point");
  need(ellcard(A)==12 && lift(ellmul(A,P,4))==[0,8],"Kummer class");
  my(bad=Vec(G[4][,1]),B=select(p->ellap(E,p)==1 && valuation(E.disc,p)%3==0,bad),D=select(p->elllocalred(E,p)[4]%3==0,bad));
  need(B==[5] && D==[5],"full prime sets");
  print("Conductor, full split weight, Tamagawa weight, 4P mod 11 ",[G[1],sum(i=1,#B,3^(valuation(B[i]^2-1,3)-1)),sum(i=1,#D,3^(valuation(D[i]^2-1,3)-1)),lift(ellmul(A,P,4))]);
  [M,v]=msfromell(E,1);
  v=2*v;
  need(denominator(mseval(M,v))==1 && mseval(M,v,[oo,17/4720])==-1,"primitive lattice");
  w=row(M,v,1);
  need(w==[3,0,-3],"integral row");
  f=Mod(sum(i=1,#w,w[i]*x^(i-1)),x^2+x+1);
  need(norm(f)==27,"primitive norm");
  print("First row and primitive norm ",[w,norm(f)]);
  for(n=2,3,
    w=row(M,v,n);
    f=Mod(1,3)*sum(i=1,#w,w[i]*(1+x)^(i-1));
    my(k=valuation(f,x),b=(3^n-2+(-1)^n)/4);
    need(k==b+3 && lift(polcoef(f,k))==1,"raw order and first coefficient");
    print("Layer, raw order, coefficient, signed degree ",[n,k,lift(polcoef(f,k)),k-b]));
};
check();
quit
