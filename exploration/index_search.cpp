// Short representatives for the opposed-center recurrence. No Witt arithmetic.
// In each polynomial, bit 2*j represents U z^j, bit 2*j+1 represents T z^j.
#include <array>
#include <cstdint>
#include <iostream>
#include <string>

struct Polynomial {
    uint32_t one = 0, two = 0;

    Polynomial operator+(Polynomial t) const {
        uint32_t zero = ~(one | two), other_zero = ~(t.one | t.two);
        return {(zero & t.one) | (other_zero & one) | (two & t.two),
                (zero & t.two) | (other_zero & two) | (one & t.one)};
    }

    Polynomial scale(int coefficient) const {
        switch (coefficient % 3) {
        case 1: return *this;
        case 2: return {two, one};
        default: return {};
        }
    }

    Polynomial shift() const {return {one << 2, two << 2};}
};

struct Search {
    std::array<std::string,32> shortest{};
    std::string word;
    int limit;

    void extend(int i, int b, int m, Polynomial e, Polynomial v) {
        if (m == 0 && (e.one | e.two)) {
            unsigned bit = __builtin_ctz(e.one | e.two);
            auto &best = shortest[bit];
            if (best.empty() || word.size() < best.size()) best = word;
        }
        if (i == limit) return;
        const Polynomial u{1,0}, t{2,0};
        // The odd digit h is irrelevant in this recurrence when m vanishes.
        for (int h = 1; h <= (m == 0 ? 1 : 2); ++h) {
            auto delta = v.scale(3-b) + e.scale(h*m) + u.scale(b+12-h*m*m) + t.scale(h*m);
            auto new_v = v + delta.shift();
            for (int next : {1,2}) {
                word += char('0'+h);
                word += char('0'+next);
                extend(i+1,next,(m+3-next)%3,e+new_v.scale(3-next),new_v);
                word.resize(word.size()-2);
            }
        }
    }
};

int main(int argc,char **argv) {
    Search s;
    s.limit = argc == 2 ? std::stoi(argv[1]) : 12;
    if (argc > 2 || s.limit < 2 || s.limit > 16) return 2;
    for (int b : {1,2}) {
        s.word = "1";
        s.word += char('0'+b);
        s.extend(1,b,(4-b)%3,{},{});
    }
    std::cout << "j f center\n";
    for (int n = 2; n < 32; ++n) {
        if (!s.shortest[n].empty())
            std::cout << n/2 << ' ' << 1+n%2 << ' ' << s.shortest[n] << '\n';
    }
}
