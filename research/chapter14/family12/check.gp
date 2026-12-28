default(recover,0);
need(ok,msg)=if(!ok,error(msg));
A(x)=27*x^8-18*x^4+24*x^2-1;
B(x)=243*x^8-648*x^6+54*x^4-1;
test(F,r)={
  my(p=101,w=subst(F,x,6),N=2*r-2,H=N*(N-1)/2,E=r*(r+1)/2+(r-4)*(r-3)/2);
  my(M=matrix(N,N));
  need(w>1 && gcd(2*w,p)==1 && gcd(w,subst(deriv(F),x,6))==1,"root");
  for(i=1,N,
    my(t=6+i*p*w,y=1,q=p,f=subst(F,x,t));
    for(j=1,H+4,
      y+=q*lift(Mod((f-w*y^2)/q,p)/Mod(2*w*y,p));
      q*=p);
    need((w*y^2-f)%q==0 && y%p==1 && (t-6)%w==0,"joint class");
    M[i,]=concat(vector(r+1,j,t^(j-1)),vector(r-3,j,y*t^(j-1))));
  my(d=abs(matdet(M)));
  need(d && d%(w^E*p^H)==0,"combined divisor");
  print([w,r,E,H,valuation(d,p),gcd(d/(w^E*p^H),w)])
};
print("w, degree, cofactor exponent, auxiliary exponent, observed valuation, residual gcd");
for(r=4,8,test(A(x),r);test(B(x),r));
quit
