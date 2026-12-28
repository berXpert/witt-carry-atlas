default(recover,0);
need(ok,msg)=if(!ok,error(msg));
cap=442007406363909630128846;
cost(l,p,n)=2*l*p*(l^3*p+16*n^2)^2*(l^3*p+25*n^2);
scan(C)={
  my(limit=C*729^2*72,hits=List(),count=0,marks=List());
  forprime(l=7,sqrtnint(limit\(2*7^4),10),
    if(l%8!=5 || kronecker(5,l)!=-1 || valuation(l^2-1,3)!=1,next);
    my(inv=1/Mod(l^3,729),n=1);
    listput(marks,l);
    while(cost(l,7,n)<=limit,
      if(gcd(n,6*l)==1,
        my(p=lift(chinese(-16*n^2*inv,7/Mod(l^3,8))));
        while(cost(l,p,n)<=limit,
          if(p>5 && p!=l && isprime(p),
            my(m=l^3*p,q=(m+16*n^2)/729,r=(m+25*n^2)/72);
            need(type(q)=="t_INT" && type(r)=="t_INT","CRT");
            count++;
            if(min(q,r)>5 && #Set([l,p,q,r])==4 && isprime(q) && isprime(r),
              listput(hits,[2*l*p*q^2*r,l,p,n,q,r])));
          p+=5832));
      n+=2));
  my(V=vecsort(Vec(hits)));
  print("Marks, candidates, hits ",[Vec(marks),count,#V]);
  print("First two and last ",[V[1],V[2],V[#V]]);
  print("Mark counts ",apply(a->sum(i=1,#V,V[i][2]==a),Vec(marks)));
  V
};
rows=scan(cap);
need(#rows==89 && rows[1]==[8533889103720620666,13,227,1423,45127,710027] && rows[2][1]>rows[1][1],"unique minimum");
need(rows[#rows]==[cap,13,88499,1,266711,2700449],"archived endpoint");
model(v)=ellinit([0,-45*v[5],0,32*v[5]*v[6],0]);
for(i=1,#rows,need(ellglobalred(model(rows[i]))[1]==rows[i][1],"conductor"));
cert(v)={
  my(E=model(v),G=ellglobalred(E),M=v[1],p=v[3],q=v[5],r=v[6],l=v[2],n=v[4]);
  my(pr=[2,3,l,p,q,r],types=vector(6,i,my(t=pr[i],a=elllocalred(E,t));[t,a[1],a[2],a[4],ellap(E,t)]));
  need(E.a2==-2030715 && E.a4==1025324429728 && G[2][1]==2 && ellrootno(E)==1,"model");
  need(types==[[2,1,6,2,-1],[3,0,1,1,0],[l,1,7,3,1],[p,1,5,1,1],[q,2,3,2,0],[r,1,6,2,-1]],"local types");
  need(!issquare(E.a4) && !issquare(E.a2^2-4*E.a4),"two-isogeny");
  my(degrees=[3,5,7,11,13,17,19,37,43,67,163],probes=[3,5,11,17]);
  need(apply(t->ellap(E,t),probes)==[0,-4,-4,0],"traces");
  for(i=1,#degrees,my(a=degrees[i]);need(#select(t->M%t && a!=t && kronecker(ellap(E,t)^2-4*t,a)==-1,probes),"odd degree"));
  print("prime, conductor exponent, Kodaira code, Tamagawa, trace ",types);
};
cert(rows[1]);
