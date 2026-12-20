// Signed tests with exact integer Witt ghosts. Input lines give Z (or -), m.
// g++ -O3 -fopenmp -std=c++17 insertion_scan.cpp -lgmp -o insertion_scan
#define WITT_SUFFIX_NO_MAIN
#include "fast_suffix.cpp"
#include <algorithm>
#include <array>
#include <stdexcept>

int order(const Row& f) {
    return std::find_if(f.begin(), f.end(), [](U a){ return a != 0; }) - f.begin();
}

struct Test {
    std::string z;
    int m;
    std::array<std::string,2> output;
};

void check(Test& test) {
    const auto& z = test.z;
    int m = test.m, cap = 16*m;
    Row x = compute(z, cap, 1).front();
    if (order(x)!=m) throw std::runtime_error("incorrect depth for "+z);
    auto x2=product(x,x,3), x4=product(x2,x2,3), x8=product(x4,x4,3);
    for (int b : {1,2}) {
        std::string a(1, '0'+b);
        Row y=compute(z+a+a+"0",cap,1).front();
        Row target=compute(z+a+"0"+a+a+"0",cap,1).front();
        int t=order(y), n=order(target);
        if(t>cap || n>cap) throw std::runtime_error("overflow for "+z+a);
        auto lead=product(x8,y,3), next=product(lead,x,3);
        int diff=cap+1, refined=cap+1, endpoint=0;
        for(int i=1;i<=cap;i++) {
            U cube=(i%3 ? 0 : y[i/3]);
            U error=(target[i]+6-lead[i]-cube)%3;
            if(i==cap) endpoint=(error+b*next[i])%3;
            if(error && diff>cap) diff=i;
            if((error+b*next[i])%3 && refined>cap) refined=i;
        }
        const auto str=[](int n){return std::to_string(n);};
        test.output[b-1]=(z.empty()?"-":z)+" "+a+" "+str(m)+" "+str(t)+" "+str(y[t])
            +" "+str(n)+" "+str(target[n])+" "+str(diff)+" "+str(refined)+" "+str(endpoint);
    }
}

int main() {
    std::vector<Test> tests;
    std::string z;
    int m;
    while(std::cin>>z>>m) {
        if(z=="-") z.clear();
        if(z.size()>24 || z.find_first_not_of("012")!=std::string::npos ||
           (!z.empty() && z.back()!='0') || m<1 || m>=4096) return 2;
        tests.push_back({z,m,{}});
    }
    #pragma omp parallel for schedule(dynamic, 4)
    for(int i=0; i<(int)tests.size(); i++) check(tests[i]);
    for(const auto& t:tests) for(const auto& s:t.output) std::cout<<s<<'\n';
}
