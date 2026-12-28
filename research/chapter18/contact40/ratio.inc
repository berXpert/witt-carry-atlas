            int k=0;
            while(k<324 && (!(k%3)||!h[k]))k++;
            assert(k>=100 && k<324);
            unsigned char info[]={y[0],w[0],(unsigned char)(k-100),h[k],h[0]};
            std::cout.write((char*)info,sizeof(info));
            if(k==152 || k==155 || k==188 || k==190 || k==191 || k==196){
                int l=0;
                while(l<324 && (!(l%3)||!e[l]))l++;
                assert(k==l);
                Row r{};
                for(int i=0;i<324-k;i++){
                    int v=(i+k)%3*h[i+k];
                    for(int j=0;j<i;j++)v-=int(r[j])*((k+i-j)%3)*e[k+i-j];
                    r[i]=(v*(k%3)*e[k]%3+3)%3;
                }
                std::cout.write((char*)h.data()+k,30);
                std::cout.write((char*)r.data(),324-k);
            }
