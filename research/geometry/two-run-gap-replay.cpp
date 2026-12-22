// Origin controls and the first unchecked residue shell. Use assertions.
#define WITT_SUFFIX_NO_MAIN
#include "../../exploration/fast_suffix.cpp"
#include <algorithm>
#include <stdexcept>

int main() {
#ifdef NDEBUG
    throw std::runtime_error("Enable assertions for exact ghost division");
#endif
    struct Test { int a, b, cap, order; };
    const Test tests[] = {
        {5,3,432,411}, {5,9,11664,10953}, {11,3,11664,10953},
        {5,15,295310,295299}, {11,9,295310,295299}, {17,3,295310,295299}
    };
    for (const auto &test : tests) {
        const auto word = std::string(test.a,'1') + "2" + std::string(test.b,'1') + "2";
        const auto row = compute(word,test.cap,1).at(0);
        const auto it = std::find_if(row.begin(),row.end(),[](auto x){return x!=0;});
        assert(it != row.end() && it-row.begin()==test.order && *it==2);
        std::cout << test.a << " " << test.b << ": -" << "t^" << (it-row.begin()) << std::endl;
    }
}
