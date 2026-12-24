\\ Independent low layers using PARI's level-32 real symbols.
default(recover,0);
[M,phi]=msfromell(ellinit([-1,0]),1);
require(ok,msg)=if(!ok,error(msg));
require(mseval(M,phi,[oo,0])==1/4,"base period");
check(d)={
  my(E=ellinit([-d^2,0]),delta=quaddisc(d),u=select(t->gcd(t,delta)==1,[1..delta]));
  my(r=apply(i->i/delta,u),chi=apply(i->kronecker(delta,i),u));
  require(ellap(E,3)==0 && ellrootno(E)==1,"supersingular and root number");
  require(ellcard(ellinit(E,7))==8,"no rational 3-torsion");
  require(ellglobalred(E)[1]==if(d%2,32,16)*d^2,"conductor");
  require(sum(i=1,#u,chi[i]*mseval(M,phi,[oo,r[i]]))==0,"central value");
  my(P=if(d==1745,
    [[-900,44850],[-321616020544/2188087729,2157659144941632696/102352179699433]],
    [[-1058,-49680],[-742125666397895310593601908258/2596170866516310698054356401,
                   -4105972542038649824547105753630284701523470880/132281742816082741372208583715993630394601]]));
  require(ellisoncurve(E,P)==[1,1],"point equations");
  for(i=1,2,
    my(q=[11,59][i],e=ellinit(E,q));
    require(ellcard(e)==q+1,"orders");
    print(lift(apply(t->ellmul(e,t,(q+1)/3),P)))
  );
  for(n=1,4,
    my(b=3^(n+1),g=Mod(4,b));
    print(vector(3^n,j,my(t=lift(g^(j-1))/b);
        4*sum(i=1,#u,chi[i]*mseval(M,phi,[oo,t+r[i]]))))
  )
};
check(1745);
check(1858);
quit
