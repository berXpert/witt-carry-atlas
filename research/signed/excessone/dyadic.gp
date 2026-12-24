default(recover,0);
need(ok,msg)=if(!ok,error(msg));
test(l,p,n)={
  my(m=l^3*p,q=(m+16*n^2)/729,r=(m+25*n^2)/72);
  my(E=ellinit([0,-45*q,0,32*q*r,0]),P=[4*n^2/81,4*n*(729*q+2*n^2)/729],Q=[9*q,6*q*n]);
  need(ellisoncurve(E,[P,Q])==[1,1] && q%8==7 && n%2 && n%3,"sections");
  my(ch=[2,0,1,0],F=ellchangecurve(E,ch),U=ellchangepoint(P,ch),V=ellchangepoint(Q,ch));
  need(F.a1==1 && F.a2==(-45*q-1)/4 && F.a4==2*q*r && valuation(F.disc,2)==2,"minimal");
  need(ellap(F,2)==-1 && elllocalred(F,2)[4]==2,"nonsplit");
  need(ellisoncurve(F,[U,V])==[1,1] && valuation(U[1],2)==0 && valuation(U[2],2)>=0 && valuation(V[1],2)==-2,"at two");
  need(valuation(P[1],3)==-4 && valuation(elladd(E,Q,[0,0])[1],3)==-2,"at three");
  need(ellap(E,l)==1 && elllocalred(E,l)[4]==3,"mark");
  for(i=1,2,need(valuation([P,Q][i][1]-45*q/2,l)==0,"smooth"));
  my(h=3^(valuation(l^2-1,3)-1));
  print("ell, H, degree lower bound ",[l,h,h+3])
};
