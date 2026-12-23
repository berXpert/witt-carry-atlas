\\ PARI/GP 2.19.1. Point fields from both CM eigenlines.
E=ellinit([-34^2,0]);
require(ok,msg)=if(!ok,error(msg));
field(p,j)={
  my(h=elldivpol(E,p),v=ellxn(E,j),g=gcd(h,v[1]+x*v[2]),w,K);
  require((j^2+1)%p==0 && poldegree(g)==p-1,"CM lines");
  w=polresultant(g,y^2-(x^3-34^2*x),x);
  w=w/content(w);
  require(poldegree(w)==2*(p-1) && polisirreducible(w),"point orbit");
  if(p==5,require(w==125*y^8-135942788608*y^4+38182730939089616896,"octic"));
  K=nfinit(w,3)[1];
  require(nfcertify(K)==[] && K.sign==[0,p-1],"maximal order");
  print("p = ",p,", degree = ",poldegree(w),", abs discriminant factors = ",Mat(factor(abs(K.disc))));
  K
};
decomp(K,q)=vecsort(apply(r->[r.e,r.f],idealprimedec(K,q)));
five()={
  my(K=field(5,2),B=bnfinit(K,1),primes,P=[-2,48],Q=[-16,120],lines,flags);
  require(abs(K.disc)==2^18*5^3*17^4,"5 discriminant");
  require(bnfcertify(B)==1 && B.cyc==[10,2] && B.tu[1]==4,"class and roots");
  print("certified class group ",B.cyc,", roots of unity ",B.tu[1]);
  primes=apply(q->decomp(K,q),[2,5,17]);
  require(primes==[[[8,1]],[[1,4],[4,1]],[[2,1],[2,1],[2,2]]],"5 primes");
  print("5: (e,f) above 2,5,17 ",primes);
  require(ellisoncurve(E,P)&&ellisoncurve(E,Q),"points");
  lines=concat([Q],vector(5,j,elladd(E,P,ellmul(E,Q,j-1))));
  for(i=1,2,
    my(q=[13,19][i],F=ellinit([-34^2,0],q));
    require(ellcard(F)==20,"reduction");
    flags=apply(R->ellmul(F,R,4)==[0],lines);
    require(flags==vector(6,j,j==3+i),"line tests");
    print("zero flags mod ",q," ",flags));
};
seventeen()={
  my(K=field(17,4),a=decomp(K,2),b=decomp(K,17));
  require(abs(K.disc)==2^72*17^23,"17 discriminant");
  require(a==[[8,4]]&&b==[[2,4],[2,4],[16,1]],"17 primes");
  print("17: (e,f) above 2,17 ",[a,b]);
  forprime(q=2,47,
    if(q!=2&&q!=17,require(vecmin(apply(r->r.f,idealprimedec(K,q)))>=4,"small norm")));
  print("Other primes through 47 have residue degrees >= 4.");
};
iferr(five();seventeen(),err,print(err);quit(1));
quit(0);
