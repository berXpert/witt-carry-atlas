default(recover,0);
need(ok,msg)=if(!ok,error(msg));
row(M,v,n)=vector(3^n,j,mseval(M,v,[oo,(4^(j-1)%3^(n+1))/3^(n+1)]));
ord(w)=valuation(Mod(1,3)*sum(i=1,#w,w[i]*(1+x)^(i-1)),x);
check()={
  my(E=ellinit([1,-1,1,-13,-11]),M,v,a,b);
  need(E.disc==2^6*11*67 && gcd(E.c4,E.disc)==1,"minimal multiplicative");
  need(ellglobalred(E)[1]==1474 && ellrootno(E)==1,"level or sign");
  need(vector(4,i,ellap(E,[2,3,11,67][i]))==[1,0,-1,-1],"traces");
  [M,v]=msfromell(E,1);
  need(denominator(mseval(M,v))==1 && mseval(M,v,[oo,5/1474])==1,"lattice");
  a=row(M,v,1); b=row(M,v,2);
  need(a==[-1,-1,-1] && b==[2,0,2,1,1,2,0,2,-1],"rows");
  need(ord(a)==2 && ord(b)==4 && valuation(vecsum(a),3)==1,"orders");
  print("1474 rows ",[a,b]);
  print("Raw orders and first augmentation ",[ord(a),ord(b),vecsum(a)]);
};
check();
quit
