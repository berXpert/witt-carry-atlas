default(recover,0);
T=x^8-54*x^4+648*x^2-243;
F=bnfinit(T,1);
if(!bnfcertify(F),error("class data"));
print([F.sign,F.no,F.reg,F.tu[1],F.disc]);
res19=2^F.sign[1]*(2*Pi)^F.sign[2]*F.no*F.reg/(F.tu[1]*sqrt(abs(F.disc)));
constant19(Y)={
 my(C=res19^-2);
 forprime(p=2,Y,
   my(d=if(p<=3,apply(w->w.f,idealprimedec(F.nf,p)),Vec(factormod(T,p,1)[,1])));
   my(r=sum(i=1,#d,d[i]==1),v=if(p<=3,0,if(p==11||p==23,1,2*r)));
   if((p==13||p==103) && r,error("denominator roots"));
   C*=(1-v/p)*prod(i=1,#d,(1-p^-d[i])^-2));
 print([Y,C,C*12/13,C*102/103])
};
constant19(1000000);
quit
