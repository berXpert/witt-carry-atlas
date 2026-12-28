    void test(const Row& X,const Row& Y,std::string tail,int cut,int prefix,std::string original){
        int d=tail[40]-48;
        int step=1;
        for(int j=0;j<12&&tail[j]=='0'&&tail[j+20]=='0';j++)step*=3;
        int m=original[3]-48,z=Y[0],count=0;
        int pos[14],err[14];
        if(tail[41]=='0'){
            for(int j=0,jump=cut;j<14;j++,jump/=3){
                if(tail[42+j]=='0')continue;
                assert(jump);
                pos[count]=2*cut-jump;
                err[count++]=tail[42+j]-48;
                while(pos[count-1]%step)step/=3;
            }
        }
        int end=tail[41]=='1'?cut:2*cut;
        int ix=0;
        for(int k=(tail[56]-48)*step;k<end;k+=step){
            int v=0,t=k;
            if(ix<count&&pos[ix]==k)v=err[ix++];
            for(int j=0;j<20;j++){
                int x=tail[j]-48,y=tail[20+j]-48;
                if(t>=410 && t<=485)
                    assert(((1+m*z)*x+(j?tail[19+j]-48:0))%3==0);
                if(t<729)v+=x*X[2187+t];
                if(t<1458)v+=y*Y[2187+t];
                if(t%3)break;
                t/=3;
            }
            if(v%3){
                if(k>100000){assert(d==0 && !(k%81));hist[110000+k/81]++;}
                else {assert(k+100000*d<110000);hist[100000*d+k]++;}
                return;
            }
        }
        if(trace)std::cout<<"fail "<<prefix<<" "<<original<<" "<<cut<<"\n";
        hist[119999]++;
    }
};
