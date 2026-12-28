    void test(const Row& X,const Row& Y,std::string tail,int cut,int prefix,std::string original){
        int d=tail[40]-48;
        int step=1,start=0;
        while(start<16&&tail[start]=='0'&&tail[start+20]=='0'){step*=3;start++;}
        int m=original[3]-48,z=Y[0],count=0;
        int pos[18],err[17];
        if(tail[41]=='0'){
            for(int j=0,jump=cut;j<17;j++,jump/=3){
                if(tail[42+j]=='0')continue;
                assert(jump);
                pos[count]=2*cut-jump;
                err[count++]=tail[42+j]-48;
            }
        }
        int end=tail[41]=='1'?cut:2*cut;
        if(tail[59]=='1')end=std::min(end,4782969);
        pos[count]=end;
        int ix=0,index=0,linear=0;
        for(;;){
            int k=std::min(linear,pos[ix]);
            if(k>=end)break;
            int v=0;
            if(pos[ix]==k)v=err[ix++];
            if(linear==k){
                int t=index++;
                linear+=step;
                for(int j=start;j<20;j++){
                    int x=tail[j]-48,y=tail[20+j]-48;
                    if(t>=330 && t<=485 && ((1+m*z)*x+(j?tail[19+j]-48:0))%3){
                        counts[{d,cut,-2}]++;return;
                    }
                    if(t<729)v+=x*X[2187+t];
                    if(t<1458)v+=y*Y[2187+t];
                    if(t%3)break;
                    t/=3;
                }
            }
            if(k==0 && tail[59]=='1' && v%3)continue;
            if(v%3){
                counts[{d,k>=cut?cut:0,k}]++;
                return;
            }
            if(k==0 && tail[59]=='1')return;
        }
        counts[{d,cut,-1}]++;
    }
};
