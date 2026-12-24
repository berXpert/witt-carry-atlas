\\ Load the definitions before run() in ../quartic/sweep.gp.
default(recover,0);
points(d,E,r)={
  my(P=r[4]);
  if(#P<2,
    require(d==1858,"missing points");
    P=ellrank(ellinit([4*d^2,0]),2)[4];
    P=apply(t->my(x0=t[1],y0=t[2]);[y0^2/(4*x0^2),y0*(4*d^2-x0^2)/(8*x0^2)],P)
  );
  require(#P==2 && ellisoncurve(E,P)==[1,1],"points");
  ellsaturation(E,P,7)
};
scan(n)={
  my(mp=mspadicinit(M,3,n,1),lp=logs(0,n),lm=logs(1,n),E,r,P,a,count=0);
  for(d=1001,2000,if(d%3 && issquarefree(d),
    count++;
    E=ellinit([-d^2,0]);r=ellrank(E);
    if(r[1]==2 && r[2]==2,
      P=points(d,E,r);
      a=compare(d,P,n,mp,lp,lm,0);
      print(a," ",P)
    )
  ));
  print("tested ",count)
};
scan(work);
quit
