\\ The CM point field at 5. Certification of the class group is the slow step.
default(recover,0);
require(ok,s)=if(!ok,error(s));
d=1513;
E=ellinit([-d^2,0]);
v=ellxn(E,2);
g=gcd(elldivpol(E,5),v[1]+x*v[2]);
require(g==5*x^4-2*d^2*x^2+d^4,"doubling condition");
w=polresultant(g,y^2-x^3+d^2*x,x);
w=w/content(w);
require(poldegree(w)==8 && polisirreducible(w),"octic");
print("point field: ",w);
K=nfinit(w,3)[1];
require(nfcertify(K)==[] && K.sign==[0,4],"maximal order");
require(abs(K.disc)==2^16*5^3*17^4*89^4,"discriminant");
decomposition=vecsort(apply(r->[r.e,r.f],idealprimedec(K,5)));
require(decomposition==[[1,4],[4,1]],"decomposition at 5");
B=bnfinit(K,1);
require(B.cyc==[10,2,2,2,2,2] && B.tu[1]==4,"class and roots");
require(bnfcertify(B)==1,"class group certification");
print("5-adic (e,f) ",decomposition,", certified class group ",B.cyc,", roots of unity ",B.tu[1]);
quit
