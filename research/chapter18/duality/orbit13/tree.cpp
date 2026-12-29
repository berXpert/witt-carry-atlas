// Exhaust all changes of the readings at z=66 down to z=36.
// Represent a five-vector by its low-first ternary digits.
#include <cassert>
#include <cstdio>
#include <cstdint>

using Code = uint8_t;
constexpr int cut = 67, low = 36, width = 71;
Code plus3[243][243], scale[3][243], x[cut-low][4][width];
Code change[width], original[258][4];
bool occupied[4][243];
int offsets[cut-low+1];
long long countAt[cut];

void visit(int z) {
    int i=z-low, j=offsets[i], end=offsets[i+1];
    Code base[4];
    for(int w=0;w<4;w++) {
        base[w]=original[z][w];
        for(int k=end;k<width;k++)
            base[w]=plus3[base[w]][scale[x[i][w][k]][change[k]]];
    }
    // First two suffixes use just column j. On a double step
    // the other two also use j+1. The driver checks this shape.
    for(int a=0;a<243;a++) {
        Code out[4];
        for(int w=0;w<4;w++)
            out[w]=plus3[base[w]][scale[x[i][w][j]][a]];
        if(occupied[0][out[0]] || occupied[1][out[1]]) continue;
        change[j]=a;
        bool two=end==j+2;
        for(int b=0;b<(two?243:1);b++) {
            Code y[4]={out[0],out[1],out[2],out[3]};
            if(two) {
                change[j+1]=b;
                for(int w=2;w<4;w++)
                    y[w]=plus3[y[w]][scale[x[i][w][j+1]][b]];
            }
            if(occupied[2][y[2]] || occupied[3][y[3]]) continue;
            countAt[z]++;
            if(z==37) for(int k=j;k<width;k++) assert(change[k]==0);
            if(z==low) continue;
            for(int w=0;w<4;w++) occupied[w][y[w]]=true;
            visit(z-1);
            for(int w=0;w<4;w++) occupied[w][y[w]]=false;
        }
    }
}

int main() {
    for(int i=0;i<243;i++) for(int j=0;j<243;j++) {
        for(int p=1;p<243;p*=3) plus3[i][j]+=(i/p+j/p)%3*p;
        scale[1][i]=i;
        scale[2][i]=plus3[i][i];
    }
    if(fread(original,1,sizeof original,stdin)!=sizeof original ||
       fread(x,1,sizeof x,stdin)!=sizeof x) return 1;
    for(int& k:offsets) k=getchar();
    assert(offsets[cut-low]==width);
    for(int z=cut;z<258;z++) for(int w=0;w<4;w++)
        occupied[w][original[z][w]]=true;
    visit(cut-1);
    for(int z=cut-1;z>=low;z--) printf("%d %lld\n",z,countAt[z]);
}
