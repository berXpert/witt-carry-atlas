// Independent scaled difference calculation for the two 53-unit boundary prefixes.
// The output is X,Y at stripped indices 0..3644, in increasing prefix order.
#include <algorithm>
#include <gmpxx.h>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <string>
#include <vector>

using Row = std::vector<int>;
using Table = std::vector<Row>;
constexpr int sizeRow = 12393, length = 17, scale = 6561;
constexpr int modulus = 3*scale, high = 387420489; // 3^18
using Block = std::array<std::uint32_t,3>;
static_assert(sizeof(Block)==12);

// No inter-block carries: sizeRow * (high-1)^2 < 2^96.
Row multiply(const Row& a, const Row& b) {
    std::vector<Block> buf(2*sizeRow);
    auto pack = [&](const Row& v) {
        mpz_class r;
        for (int i=0; i<sizeRow; i++) buf[i][0]=v[i];
        mpz_import(r.get_mpz_t(),sizeRow,-1,12,-1,0,buf.data());
        return r;
    };
    mpz_class x = pack(a)*pack(b);
    std::size_t count;
    std::fill(buf.begin(),buf.end(),Block{});
    mpz_export(buf.data(),&count,-1,12,-1,0,x.get_mpz_t());
    Row c(sizeRow);
    for (int i=0; i<sizeRow; i++) {
        auto z=buf[i];
        std::uint64_t h=z[2];
        h=((h<<32)+z[1])%high;
        c[i]=((h<<32)+z[0])%high;
    }
    return c;
}

Table delta(int b, Row a, int lengthHere) {
    Table result(lengthHere,Row(sizeRow));
    a[0]=b;
    std::int64_t d=1;
    Row last(sizeRow);
    for (int j=0; j<=lengthHere; j++) {
        // a = (b + input)^(3^j). Ignore its constant coefficient.
        for (int i=1; i<sizeRow; i++) {
            auto w=std::int64_t(scale)*a[i];
            assert(w%d==0);
            int t=w/d%modulus;
            if (j) result[j-1][i]=(modulus+t-last[i])%modulus;
            last[i]=t;
        }
        if (j<lengthHere) a=multiply(multiply(a,a),a);
        d*=3;
    }
    return result;
}

Table subtract(Table x, const Table& y) {
    for (std::size_t j=0; j<x.size(); j++)
        for (int i=0; i<sizeRow; i++)
            x[j][i]=(x[j][i]+modulus-y[j][i])%modulus;
    return x;
}

Row lift(Row a) {
    for (auto& t:a) {
        assert(t%scale==0);
        t/=scale;
    }
    return a;
}

Table step(Table t, int b) {
    auto a=lift(t[0]);
    t.erase(t.begin());
    return subtract(t,delta(b==2?high-1:b,a,t.size()));
}

int main() {
    std::uint32_t one=1;
    assert(*reinterpret_cast<unsigned char*>(&one)==1); // little-endian blocks
    Row x(sizeRow);
    x[1]=1;
    Table root=subtract(delta(0,x,length),delta(1,x,length));
    for (char c:std::string("2111")) root=step(root,c-'0');
    for (int b:{1,2}) {
        Table t=step(root,b);
        for (char c:std::string("2122112212")) t=step(t,c-'0');
        auto A=lift(t[0]), B=lift(step(t,0)[0]);
        for (int i=0; i<sizeRow; i++) B[i]=(B[i]-A[i]+3)%3;
        auto print=[](const Row& a,int start) {
            for (int i=0; i<start; i++) assert(!a[i]);
            for (int i=0; i<=3644; i++) std::cout<<a[start+i];
            std::cout<<'\n';
        };
        print(A,4374);
        print(B,8748);
    }
}
