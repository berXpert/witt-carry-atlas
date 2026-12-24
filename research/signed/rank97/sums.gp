default(recover,0);
H=ellinit([-363352,77839728]);
P=2^80;
B=300000;
A=ellan(H,81*B);
if(ellap(H,2)!=0,error("base curve at 2"));

row(d,q)={
 my(E=ellinit([-363352*d^2,77839728*d^3]),M=ellglobalred(E)[1]);
 if(ellap(E,2)!=0 || ellrootno(E)!=1,error("local or global sign"));
 my(W=floor(P*exp(-2*Pi/sqrt(M))),D=4*d,V=vector(D,j,kronecker(d,j)),R=vector(q));
 forstep(k=q*B,1,-1,my(j=(k-1)%q+1);R[j]=(W*R[j])\P+(P*A[k]*V[(k-1)%D+1])\k);
 print([d,q,M,W,R]);
};
forstep(d=91,97,6,for(n=1,3,row(d,3^(n+1))));
quit
