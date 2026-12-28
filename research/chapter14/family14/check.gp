default(recover,0);
need(ok,msg)=if(!ok,error(msg));
A(x)=27*x^8-18*x^4+24*x^2-1;
B(x)=243*x^8-648*x^6+54*x^4-1;
trial(f,X,m,n,t=0)={
  my(N=if(t,t^2*(t+3)/2,n^8*subst(f,x,m/n)),P=sqrtnint(N,3),D=sqrtnint(P,3),H=sqrtnint(P^4,5));
  my(last=0,w0=0,far=0,near=0,pr=0,exact=0,peak=0,seen=Map(),hit=Map());
  if(!t,need(gcd(m,n)==1 && m%6==0 && m>13*X && m<=14*X && n>X && n<=2*X,"box"));
  need(H<P && 2*H<P^2 && P^3<=N && N<=2*P^3,"scales");
  for(p=P+1,2*P,
    my(w=(N+p^2\2)\p^2,c=w*p^2-N);
    if(abs(c)>H,next);
    my(h=p-last,k=w0-w);
    if(h>D,far++,
      near++;
      need(k>=0 && k<=4*h+2,"difference");
      my(v=0);
      if(mapisdefined(seen,[h,k],&v),need(p-v<=11,"spacing"),mapput(seen,[h,k],p)));
    my(v=0);
    mapisdefined(hit,c,&v); mapput(hit,c,v+1);peak=max(peak,v+1);
    if(isprime(p),pr++;exact+=(c==0));
    last=p;w0=w);
  need(far<=1+P\D && near<=12*sum(i=1,D,4*i+3),"total");
  if(t,need(isprime(t) && isprime(t+2) && near && pr>=2 && exact && mapisdefined(hit,-2),"synthetic twins"));
  print([X,m,n,P,H,far,near,pr,exact,peak])
};
print("X,m,n,P,H,far,near,prime hits,central prime hits,peak");
for(j=1,2,for(i=1,3,trial(if(j==1,A(x),B(x)),[4,7,9][i],[54,96,120][i],[5,11,13][i])));
trial(0,0,0,0,10007);
quit
