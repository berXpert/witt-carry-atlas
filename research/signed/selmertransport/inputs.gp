\\ Exact old twist sums, local groups and rational Kummer tests.
default(recover,0);
require(ok,msg)=if(!ok,error(msg));
B=ellinit([-1,0]); [M,f]=msfromell(B,1);
singular(E,P,l)={
  my(x0=Mod(P[1],l),y0=Mod(P[2],l));
  y0==0 && 3*x0^2+E.a4==0
};
verify(d,P,Q)={
  my(D=quaddisc(d),E=ellinit([-d^2,0]),w=if(D==d,1,2));
  my(H=ellinit([-d^2*(23^4+18*3^2*23^2-27*3^4),4*d^3*3*23*(23^4+27*3^4)]));
  my(s=sum(a=1,D,kronecker(D,a)*mseval(M,f,[oo,a/D]))/w);
  require(s==4 && ellap(E,3)==0 && ellap(H,3)==0,"central value or reduction");
  require(ellglobalred(E)[1]==32*d^2 && ellglobalred(H)[1]==32*d^2*37*1297,"levels");
  require(ellisoncurve(H,P) && ellisoncurve(H,Q),"rational points");
  print("d D s_d ",[d,D,s]);
  for(i=1,2,
    my(l=[37,1297][i],g=ellgroup(E,l),loc=elllocalred(H,l));
    my(a=singular(H,P,l),b=singular(H,Q,l));
    require(g==[[6,6],[36,36]][i],"full old 3-torsion");
    require(loc[1]==1 && loc[2]==7 && loc[4]==3 && ellap(H,l)==1,"split I3");
    require(valuation(H.disc,l)==3 && valuation(l-1,3)==2*i,"local orders");
    require([a,b]==if(i==2,[1,1],if(d==91,[0,1],[1,0])),"components");
    print("prime, old group, new I-index, split trace, nonzero components ",
          [l,g,valuation(H.disc,l),ellap(H,l),a,b])
  );
  my(R=ellmul(H,if(d==91,P,Q),4));
  require(R!=[0] && valuation(R[1],3)==-2 && valuation(R[2],3)==-3,"formal point");
  print("pure 1297, z(4R)/3 mod 3 ",[if(d==91,"P","Q"),lift(Mod(-R[1]/(3*R[2]),3))])
};
verify(91,[20024,2536932],[57743673/841,323326991247/24389]);
verify(97,[4412,7486284],[221812950844/1771561,94490432812124196/2357947691]);
quit
