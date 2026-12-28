attempt(i,C)={
 print("ellrank effort 0, supplied P and Q, i=",i);
 iferr(alarm(12,print(ellrank(C[1],0,[C[2],C[3]]))),err,print(errname(err)))
};
attempt(12334,left);
attempt(17306,right);
