            // k and l are orders after deleting cubes in stripped H and E.
            int k=0,l=0;
            while(k<324 && (!(k%3)||!h[k]))k++;
            while(l<324 && (!(l%3)||!e[l]))l++;
            assert(k>=100 && k<324);
            Row r{};
            int first=0;
            if(k==l){
                for(int i=0;i<324-k;i++){
                    int v=(i+k)%3*h[i+k];
                    for(int j=0;j<i;j++)v-=int(r[j])*((k+i-j)%3)*e[k+i-j];
                    r[i]=(v*(k%3)*e[k]%3+3)%3;
                    if(i%3 && r[i]){
                        first=i;
                        break;
                    }
                }
            }
            unsigned char info[]={y[0],w[0],(unsigned char)(k-100),h[k],
                (unsigned char)(k==l), (unsigned char)first,
                first==0?(unsigned char)0:r[first],h[0]};
            std::cout.write((char*)info,sizeof(info));
