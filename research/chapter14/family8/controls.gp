default(recover,0);
control(A,B,K,expected)={
  my(E=ellinit([0,A,0,B,0]),D=100000,V=ellan(E,K\D),base=primepi(D));
  my(calls=base+sum(i=1,#V,if(V[i],primepi(K\i)-base,0)));
  if(calls!=expected,error("control count"));
  print(K," calls ",calls)
};
control(66060,-92666032,7951770,1044778);
control(301500,-12569200,14822028,1736026);
quit
