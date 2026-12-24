\\ Rank two via 2-isogeny, with one high-splitting I_3 prime.
default(recover,0);
need(ok,msg)=if(!ok,error(msg));
test(l,p,n)={
  my(m=l^3*p,q=(m+16*n^2)/729,r=(m+25*n^2)/72);
  need(gcd(n,6*l)==1 && #Set([l,p,q,r])==4,"coprimality");
  for(i=1,4,my(v=[l,p,q,r][i]);need(type(v)=="t_INT" && v>5 && isprime(v),"prime"));
  need(l%8==5 && kronecker(5,l)==-1 && m%8==7,"residues");
  my(E=ellinit([0,-45*q,0,32*q*r,0]),F=ellinit([0,90*q,0,m*q,0]));
  need(E.a2^2-4*E.a4==F.a4 && E.disc==2^14*q^3*r^2*m,"isogeny and discriminant");
  need(ellisoncurve(E,[9*q,6*n*q]) && ellisoncurve(F,[-9*q,-12*n*q]),"points");
  need(ellap(E,3)==0 && E.disc%3 && ellap(E,l)==1,"reductions");
  need(elllocalred(E,l)[2]==7 && elllocalred(E,p)[2]==5,"I3 and I1");
  need(kronecker(90*q,l)==1 && kronecker(2,l)==-1,"local condition");
  need(ellrootno(E)==1,"root number");
  my(h=3^(valuation(l^2-1,3)-1),N=27*h);
  print("l p q r, shift, layer, lower bound ",[l,p,q,r,h,valuation(N,3),(N-2+(-1)^valuation(N,3))/4+h])
};
\\ The odd 2-adic descent on the isogenous model.
check2()={
  forstep(d=3,7,2,forstep(q=7,31,8,forstep(r=1,7,2,for(x=0,63,
    my(u=((d*x^2+45*q)^2-128*q*r)*d);
    need(!issquare(Mod(u,2048)),"2-adic obstruction")
  ))))
};
check2();
test(13,88499,1);
test(37,1944011,1);
test(757,6068747,1);
test(2917,993611,1);
test(411157,49422539,1);
test(603613,12278531,1);
test(866053,86315771,1);
test(2598157,661187,1);
test(4960117,24729851,1);
test(19131877,32393099,1);
test(401769397,49037627,1);
quit
