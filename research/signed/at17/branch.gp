\\ Work directly at denominator 89 * 289 with level-32 real symbols.
run()={
  my(E=ellinit([-1513^2,0]), P=[-1088,34680], Q=[-1225,-31080], R, images);
  my(B=ellinit([-89^2,0]), M,s,J=vector(289), L=89*289, row=vector(17), moments);
  if(ellisoncurve(E,[P,Q])!=[1,1],error("rational points"));
  for(i=1,2,
    my(q=[1019,3331][i]);
    R=ellinit(E,q);
    if(!isprime(q) || ellcard(R)!=q+1 || (q+1)%17,error("projection"));
    images=lift([ellmul(R,P,(q+1)/17),ellmul(R,Q,(q+1)/17)]);
    if(images!=[[[193,933],[0]],[[0],[1159,2667]]][i],error("images"));
    print("E1513 projections ",q," ",images));
  if(ellglobalred(B)[1]!=32*89^2 || ellap(B,17)!=2,error("curve"));
  [M,s]=msfromell(ellinit([-1,0]),1);
  if(mseval(M,s,[oo,0])!=1/4,error("period"));
  for(j=1,17,for(i=1,16,J[lift(Mod(89,289)*i^17*18^(j-1))]=j));
  for(b=1,L\2,if(gcd(b,L)==1,
    row[J[b%289]]+=4*kronecker(1513,b)*mseval(M,s,[oo,b/L])));
  moments=vector(3,k,sum(j=1,17,binomial(j-1,k-1)*row[j]));
  if(moments!=[0,408,3640],error("moments"));
  for(h=1,16,
    if(valuation(norm(Mod(sum(j=1,17,row[j]*x^(h*(j-1))),polcyclo(17))),17)!=2,
       error("cyclotomic norm")));
  print("E89 trace ",ellap(B,17));
  print("Tame row ",row);
  print("Moments ",moments);
  print("All 16 primitive wild values have v17 = 2/16.");
};
iferr(run(),ex,print(ex);quit(1));
quit(0);
