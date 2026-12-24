\\ The Hesse member of y^2=x^3-x at t=3/23, twisted by d.
default(recover,0);
require(ok,msg)=if(!ok,error(msg));
curve(a,b,d)=ellinit([-d^2*(b^4+18*a^2*b^2-27*a^4),d^3*4*a*b*(b^4+27*a^4)]);
pencil(t)={
  my(D=1-18*t^2-27*t^4,c=3*t+9*t^3,X=D*x+c,G=x^3+3*t*x^2*(1-3*t*x)-x*(1-3*t*x)^2+t*(1-3*t*x)^3);
  my(B=1+18*t^2-27*t^4,C=4*t*(1+27*t^4));
  require(D^2*G==X^3-B*X+C,"pencil coordinates");
  require(4*B^3-27*C^2==4*D^3,"discriminant")
};
pencil(y);
project(E,p,P,Q,sign)={
  my(H=ellinit(E,p),m=ellcard(H));
  require(m%3==0 && m%9 && E.disc%p,"good projection");
  my(U=ellmul(H,P,m/3),V=ellmul(H,Q,m/3));
  require(U!=[0] && V==ellmul(H,U,sign),"projected relation");
  print([p,m,lift(U),lift(V)])
};
verify(d,P,Q)={
  my(H=ellminimalmodel(curve(3,23,d)),E=ellinit([-d^2,0]),N=32*d^2);
  require(ellglobalred(E)[1]==N && ellglobalred(H)[1]==N*37*1297,"levels");
  require(denominator(H.j)>1 && ellrootno(H)==1,"non-CM, even");
  require(ellap(E,3)==0 && ellap(H,3)==0,"supersingular");
  for(i=1,2,
    my(p=[37,1297][i]);
    require(ellap(E,p)==2 && ellap(H,p)==1,"Euler factors")
  );
  require(ellisoncurve(H,P) && ellisoncurve(H,Q),"rational points");
  require(ellrank(H,0,[P,Q])[2]==2,"rank upper bound");
  print("d, minimal curve, conductor, j ",[d,H[1..5],ellglobalred(H)[1],H.j]);
  if(d==91,project(H,11,P,Q,-1);project(H,23,P,Q,0),
           project(H,23,P,Q,1);project(H,83,P,Q,0));
};
verify(91,[20024,2536932],[57743673/841,323326991247/24389]);
verify(97,[4412,7486284],[221812950844/1771561,94490432812124196/2357947691]);
quit
