default(recover,0);
need(ok,msg)=if(!ok,error(msg));
a=270;b=137;
H=ellinit([-(b^4+18*a^2*b^2-27*a^4),4*a*b*(b^4+27*a^4)]);
P=[4802944035673/531441,10533734687469162428/387420489];
Q=[61160657380201/68459076,519207611520357366445/566430394824];
need(ellisoncurve(H,[P,Q])==[1,1],"points");
pr=[11,4967,3070547];
need(gcd(a,b)==1 && H.disc==-64*prod(i=1,3,pr[i])^3,"pencil");
need(ellglobalred(H)[1]==32*prod(i=1,3,pr[i]) && ellap(H,2)==0 && ellap(H,3)==0,"levels");
signs=apply(l->ellap(H,l),pr);
need(signs==[-1,1,1],"splitting");
shifts=vector(3,i,if(signs[i]>0,3^(valuation(pr[i]^2-1,3)-1),0));
need(shifts==[0,9,19683],"degrees");
print("Hesse ",[a,b,pr,signs,shifts]);
project(l,f)={
  my(G=ellinit(H,l),m=ellcard(G),U=ellmul(G,P,m/3),V=ellmul(G,Q,m/3));
  need(valuation(m,3)==1 && U!=[0] && V==ellmul(G,U,f),"independent reductions");
  print("p, group order, point projections ",[l,m,lift(U),lift(V)])
};
project(59,-1);
project(71,0);
quit
