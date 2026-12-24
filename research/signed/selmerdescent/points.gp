\\ Direct Kummer classes in the cubic field, independent of the signed series.
default(recover,0);
require(ok,msg)=if(!ok,error(msg));
d=323;
E=ellinit([-d^2,0]);
f=y^3-3*y+1;
t=Mod(y,f);
P=[38*t^2-209*t-76,3971-1444*t];
Q=[681*t^2+789*t-379,-31268*t^2-42637*t+20119];
sg(u)=subst(lift(u),y,t^2-2);
conjpt(U)=apply(sg,U);
pts=[P,conjpt(P),conjpt(conjpt(P)),Q,conjpt(Q),conjpt(conjpt(Q))];
require(vecmin(apply(A->ellisoncurve(E,A),pts)), "cubic equations");
M=matrix(0,6);
projections(p)={
  my(H=ellinit(E,p),m=ellcard(H),R=polrootsmod(f,p),V,Z,row);
  require(isprime(p) && d%p && #R==3 && m%3==0,"good split prime");
  for(i=1,#R,
    V=apply(A->ellmul(H,subst(lift(A),y,R[i]),m/3),pts);
    Z=[0];
    for(j=1,#V,if(V[j]!=[0],Z=V[j];break));
    require(Z!=[0] && ellmul(H,Z,3)==[0],"order");
    row=apply(A->if(A==[0],0,if(A==Z,1,2)),V);
    require(apply(j->ellmul(H,Z,j),row)==V,"projection");
    M=matconcat([M;Mat(row)]);
    print([p,m,lift(R[i]),lift(Z),row])
  )
};
projections(71);
projections(107);
require(matrank(Mod(M,3))==6,"Kummer classes");
print("E323 cubic Kummer rank ",matrank(Mod(M,3)));
quit
