#define WITT_SUFFIX_NO_MAIN
#include "../../../exploration/fast_suffix.cpp"
constexpr size_t D=729, d=1134*D, e=1296*D, h=36*D;
static_assert(e+h+1 < (1<<20));
int main(int argc,char** argv){
    assert(argc==2);
    std::string end=argv[1];
    assert(end=="11" || end=="22");
    std::string word="121212121111122021102200"+end;
    assert(word.size()==26);
    auto rows=compute(word,e+h,2);
    auto& a=rows[0]; auto& b=rows[1];
    for(size_t i=0;i<d;i++) assert(a[i]==0);
    for(size_t i=0;i<e;i++) assert(b[i]==0);
    U sign=end=="11"?2:1;
    assert(a[d] && b[e]==sign);
    Row x(a.begin()+d,a.begin()+d+h+1), y(b.begin()+e,b.end());
    auto xp=x,yp=y;
    for(int i=1;i<8;i++) xp=product(xp,x,3);
    for(int i=1;i<7;i++) yp=product(yp,y,3);
    for(size_t i=0;i<=h;i++){
        U c=(yp[i]+(3-sign)*xp[i])%3;
        if(c){
            std::cout<<word<<" "<<d<<" "<<e<<" "<<a[d]<<" "<<sign<<" "<<i<<" "<<c<<" "<<8*d+i<<std::endl;
            return 0;
        }
    }
    std::cout<<"silent through "<<h<<std::endl;
    return 1;
}
