\\ Exact modular-symbol route. On stdout, one JSON row per layer.
B = ellinit([-1,0]);
[M,phi] = msfromell(B,1);
if(mseval(M,phi,[oo,0]) != 1/4, error("real period convention"));
U = select(u -> gcd(u,136)==1, [1..136]);
twistChar = apply(u -> kronecker(136,u), U);
thetaEntry(t) = sum(i=1,#U, twistChar[i]*mseval(M,phi,[oo,t+U[i]/136]));
layer(n) = {
  my(b=3^(n+1), g=Mod(4,b));
  vector(3^n, j, thetaEntry(lift(g^(j-1))/b))
};
for(n=1,10, print(layer(n)));
