\\ Numerical and descent audit. No analytic Sha input.
default(recover,0);
require(ok,s)=if(!ok,error(s));
d=1513;
P=[-1088,34680];Q=[-1225,-31080];
U=[65025/64,52093695/512];V=[75650/49,45783380/343];
audit(a,L,n,r,t)={
  my(E=ellinit([a,0]),des=ellrank(E),sel=ell2cover(E),m=ellheightmatrix(E,L),R=matdet(m));
  my(ar=ellanalyticrank(E),constant=ellbsd(E));
  require(ellisoncurve(E,L)==[1,1] && R>0,"points");
  require(des[1..3]==[2,2,r] && #sel==n && elltors(E)[1]==t,"descent");
  require(ellrootno(E)==1 && ar[1]==2,"sign and numerical rank");
  require(abs(ar[2]/(2*constant*R)-2^r)<10^-20,"complex comparison");
  print("a4=",a," rank bounds and pairing rank ",des[1..3]," covers ",#sel);
  print("Reg * 10^15 rounded ",round(10^15*R)," L''/2 * 10^15 rounded ",round(10^15*ar[2]/2));
  print("BSD quotient * 10^15 rounded ",round(10^15*ar[2]/(2*constant*R)))
};
audit(-d^2,[P,Q],6,2,4);
audit(4*d^2,[U,V],3,0,2);
quit
