default(recover,0);
need(ok,msg)=if(!ok,error(msg));
A(x)=27*x^8-18*x^4+24*x^2-1;
B(x)=243*x^8-648*x^6+54*x^4-1;
need(polisirreducible(A(x)) && polisirreducible(B(x)),"octics");
print("discriminants and resultant ",[poldisc(A(x)),poldisc(B(x)),polresultant(A(x),B(x))]);
localtest(F,p,r)={
  my(N=2*r-2,h=N*(N-1)/2,w=subst(F,x,1),M=matrix(N,N));
  need(isprime(p) && (2*w)%p,"unit branch");
  for(i=1,N,
    my(t=1+i*p,y=1,q=p,f=subst(F,x,t));
    for(j=1,h+4,
      y+=q*lift(Mod((f-w*y^2)/q,p)/Mod(2*w*y,p));
      q*=p);
    need((w*y^2-f)%q==0 && y%p==1,"lift");
    M[i,]=concat(vector(r+1,j,t^(j-1)),vector(r-3,j,y*t^(j-1))));
  my(d=matdet(M));
  need(d && valuation(d,p)>=h,"p-adic determinant");
  print("degree, prime, predicted, observed ",[r,p,h,valuation(d,p)])
};
for(r=4,7,localtest(A(x),101,r);localtest(B(x),101,r));
parity()={
  my(total=0,raw=0,distinct=0,flip=0,even=0,exceptional=0);
  forstep(m=6,600,6,for(n=1,m\6,
    if(gcd(m,n)!=1,next);
    my(a=n^8*A(m/n),b=n^8*B(m/n),F=matconcat([factor(a);factor(b)]),R=Vec(F[,1]),E=Vec(F[,2]));
    need(gcd(a,b)==1 && factorback(F)==a*b && vecmin(apply(isprime,R)),"support");
    my(t=(-1)^sum(i=1,#E,E[i]),s=moebius(vecprod(R)),v=sum(i=1,#E,E[i]%2==0));
    need(s==(-1)^#R && s==t*(-1)^v,"parity");
    total++;raw+=t;distinct+=s;even+=(s==1);
    if(v%2,flip+=t;exceptional++)
  ));
  need(2*even==total+raw-2*flip && distinct==raw-2*flip && exceptional>0,"signed count");
  print("pairs, even, distinct sum, multiplicity sum, switches, signed switches ",[total,even,distinct,raw,exceptional,flip])
};
parity();
quit
