\\ Check F^+ and F^- at cube roots for d=323 via exact modular symbols.
\\ n odd gives (F^+)' at T=zeta-1, n even gives F^- itself, up to the layer error.
[M,phi]=msfromell(ellinit([-1,0]),1);
atcube(n)={
  my(delta=1292,u=select(j->gcd(j,delta)==1,[1..delta]),chi=apply(j->kronecker(delta,j),u),b=3^(n+1),g=Mod(4,b),s=[0,0,0],z=Mod(x,x^2+x+1),t,v,a);
  my(theta=0);
  for(j=0,3^n-1,
    t=lift(g^j)/b;
    v=sum(i=1,#u,chi[i]*mseval(M,phi,[oo,t+u[i]/delta]));
    theta+=v*z^(j%3);
    if(j,s[1+(j-1)%3]+=j*v)
  );
  if(theta!=0,error("nonzero value at cube root"));
  if(n==1,if(s!=[0,0,0],error("level one"));return());
  a=(-1)^(n\2+1)*(s[1]+s[2]*z+s[3]*z^2)/if(n%2,3^(n\2),(1+2*z)*3^(n\2-1));
  print([n,s,lift(a),valuation(norm(a),3)/2])
};
for(n=1,10,atcube(n))
