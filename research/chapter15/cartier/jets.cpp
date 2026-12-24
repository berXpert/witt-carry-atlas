// Independent balanced local ghost replay. Only the GMP multiplication
// routine and its row types are shared with the Atlas driver.
#define WITT_SUFFIX_NO_MAIN
#include "../../../exploration/fast_suffix.cpp"
#include <stdexcept>
using namespace std;

void require(bool b) {
    if (!b) throw runtime_error("failed local Cartier check");
}

void cube(Row& a, U modulus) {
    a = product(product(a, a, modulus), a, modulus);
}

// Subtract the constant ghost at each index. At center 1, the difference
// between (1+s)^q and (-1+s)^q has only even powers. Store those in s^2.
Row jet(const string& word, int cap, int center) {
    const int top = word.size()+1, stride = center+1;
    require(top <= 21 && 1 <= cap && cap <= 157464);
    const int size = cap/stride+1;
    vector<U> p(top+2, 1);
    for (int i=1; i<=top+1; ++i) p[i] = 3*p[i-1];
    Row bin(cap+1);
    bin[0] = bin[1] = 1;
    Rows earlier;
    int carry = center;
    for (int i=1; i<=top; ++i) {
        const U q=p[i], mod=3*q;
        cube(bin, mod);
        for (int j=1; j<i; ++j) cube(earlier[j-1], p[i-j+1]);
        Row u(size);
        int x = i==top ? 0 : (word[i-1]=='1' ? 1 : -1);
        int b = x+carry;
        carry = (b==2);
        b -= 3*carry;
        require(i<top || b==0);
        u[0] = (3+b)%3;
        for (int k=1; k<size; ++k) {
            U rhs = center ? 2*bin[2*k] : mod+(k==int(q))-bin[k];
            U lhs = 0;
            for (int j=1; j<i; ++j) lhs += p[j]*earlier[j-1][k];
            const U delta = (rhs+mod-lhs%mod)%mod;
            require(delta%q==0);
            u[k] = delta/q;
        }
        earlier.push_back(std::move(u));
    }
    Row full(cap+1);
    for (int k=0; k<size; ++k) full[stride*k]=earlier.back()[k];
    return full;
}

int main(int argc, char** argv) {
    require(argc==3);
    int k=stoi(argv[1]), h=stoi(argv[2]);
    require(1<=h && h<=k && k<=9);
    int q=1;
    for (int i=0; i<k; ++i) q*=3;
    int cap=8*q;
    string w=string(2*h,'1')+"2"+string(2*(k-h),'1')+"2";
    cout<<k<<' '<<h<<' '<<cap<<' '<<w;
    for (int a : {0,1}) {
        Row u=jet(w,cap,a);
        int d=0, r=0, j=0;
        while (d<=cap && !u[d]) ++d;
        while (r<=cap && (r%3==0 || !u[r])) ++r;
        auto left=[&](int i) {return i==0 ? U(0) : u[3*i-1];};
        while (3*j+1<=cap && left(j)==u[3*j+1]) ++j;
        require(d<=cap && r<=cap && j>0 && 3*j+1<=cap);
        auto x=left(j), y=u[3*j+1];
        cout<<' '<<d<<' '<<u[d]<<' '<<r<<' '<<j<<' '<<left(j-1)<<' '<<x<<' '<<y<<' '<<(3+x-y)%3;
    }
    cout<<'\n';
}
