default(recover,0);
E=ellinit([0,-2030715,0,1025324429728,0]);
if(ellglobalred(E)[1]!=8533889103720620666,error("model"));
V=ellan(E,1087712);
for(i=1,#V,print1(if(i%3 && V[i],1,0)));
print();
quit
