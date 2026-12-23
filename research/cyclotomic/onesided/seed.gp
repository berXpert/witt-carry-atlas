p=17233921;
if(!isprime(p) || p%4!=1,error("prime"));
E=ellinit([-1156,0],p);
if(ellgroup(E)!=[63376,272],error("group"));
W=ellmul(E,ellsub(E,[-16,120],[-2,48]),466);
if(ellorder(E,W)!=68||ellmul(E,W,34)!=[Mod(34,p),Mod(0,p)],error("order"));
if(ellmul(E,W,4)[1]==-ellmul(E,W,16)[1],error("eigenline"));
print(lift(W));
