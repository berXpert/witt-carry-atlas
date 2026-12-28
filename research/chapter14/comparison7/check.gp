default(recover,0);
need(ok,msg)=if(!ok,error(msg));
D(t)=1+72*t^2+108*t^3-432*t^4;
B(t)=432*t^3-81*t^2-36*t;
A=ellinit([4,-1]); C=ellinit([-61559055161,2246552162633639]);
P=[1,2]; Q=[5,12]; R=[753886,619923143];

curve(t)={
 my(z=1-3*t*x,f=x^3-12*t*x^2*z+(4+9*t)*x*z^2+(-1+16*t)*z^3,D=polcoef(f,3));
 return(ellminimalmodel(ellinit([0,polcoef(f,2),0,D*polcoef(f,1),D^2*polcoef(f,0)])));
};
T=[1653/736,6294/2333,-9102/4559,-63363/5588,-9339/5893,-38403/1847,-26646/25129,58059/60986,162198/9911,482535/101578,-530541/138893,-769521/1499890,-667683/830618];
J=[226,208,110,538,184,166,482,140,458,116,442,548,46];
checkfiber(q,r,t)={
  my(E=curve(t),G=ellglobalred(E),ratio=G[1]/4528);
  need(denominator(ratio)==1 && gcd(4528,ratio)==1 && issquarefree(ratio),"level");
  my(bad=Vec(factor(ratio)[,1]));
  need(select(p->ellap(E,p)==1,bad)==[401,q],"exact split set");
  need(valuation(G[3],3)==2 && valuation(E.disc,q)==3 && valuation(E.disc,401)==3,"Tamagawa");
  need(valuation(E.disc,283)==1 && vector(3,i,ellap(E,[2,3,283][i]))==[0,0,-1],"retained traces");
  need(lift(Mod(t,q))==r && lift(Mod(t-69/38,401))==0,"parameter residues");
};

test(k)={
  my(s=3^(k+1));
  for(j=1,2000,
    if(j%3==0,next);
    my(q=s*j-1);
    if(!isprime(q) || (A.disc*C.disc*401)%q==0,next);
    my(F=ellinit(A,q),m=ellcard(F));
    if(m%3 || ellmul(F,P,m/3)!=[0] || ellmul(F,Q,m/3)!=[0],next);
    my(G=ellinit(C,q),h=ellcard(G));
    need(h%3==0,"trace agreement");
    if(ellmul(G,R,h/3)==[0],next);
    my(roots=polrootsmod(D(x),q),split=select(r->kronecker(lift(B(r)),q)==1,roots));
    need(#roots==2 && #split==1,"split root");
    my(r=lift(split[1]));if(D(r)%q^2==0,r+=q);
    my(t=lift(chinese([Mod(0,12*283),Mod(148108,401^2),Mod(r,q^2)])));
    need(valuation(D(t),401)==1 && valuation(D(t),q)==1,"exact valuation");
    need(j==J[k+1] && valuation(q^2-1,3)==k+1,"first hit");
    need(kronecker(B(t),401)==1 && kronecker(B(t),q)==1,"split CRT");
    if(k==1,need(D(t)%823421012137441==0 && isprime(823421012137441) && kronecker(B(t),823421012137441)==1,"extra split control"));
    checkfiber(q,lift(split[1]),T[k+1]);
    print([k,j,q,lift(split[1]),T[k+1]]);
    if(getenv("COMPARE_RANKS"),
      setrand(1);
      my(bounds=ellrank(curve(T[k+1]),2)[1..2]);
      need(bounds==[0,if(setsearch([1,5,6,8,9],k),2,0)],"rank screen");
      print("Rank interval ",bounds));
    if(k==2,
      my(w=723/5524,E=curve(w),S=[-531625397575/15376,1005656130389336109/1906624]);
      checkfiber(q,lift(split[1]),w);
      need(ellisoncurve(E,S),"second fiber point");
      setrand(1);my(U=ellrank(E,4));need(U[1..2]==[2,2],"second fiber rank");
      print("Second parameter, bounds, returned point count ",[w,U[1..2],#U[4]]));
    return());
  error("cutoff",k)
};
check()={
  my(f=D(y)*x^3+B(y)*x^2+(-144*y^2+18*y+4)*x+16*y-1,g=3*x^4+24*x^2-12*x-16);
  need(poldisc(f,x)==-283*D(y),"discriminant");
  need(3*x^4*D(-1/(3*x))==g && x^3*B(-1/(3*x))+3*x*(x^3+4*x-1)==g,"flex identities");
  need(lift(Mod(69/38,401^2))==148108,"401 residue");
  for(k=0,12,test(k));
};
check();
quit
