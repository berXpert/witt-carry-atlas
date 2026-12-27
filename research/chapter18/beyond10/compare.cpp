// One representative per observed level-seven offset.
// Less than 2^18 * 3^50 per convolution coefficient.
#define WITT_SUFFIX_NO_MAIN
#include "../../../exploration/fast_suffix.cpp"
#include <map>
#include <sstream>
int main() {
    std::map<int,std::string> sample;
    std::string line,w;
    int s,j,h;
    while(std::getline(std::cin,line)) {
        std::istringstream in(line);
        if(in>>w>>s>>j>>h && w.size()==15)
            sample.emplace(j,w+(s==1?"0211022":"0122011"));
    }
    assert(sample.size()==5);
    for(const auto& [offset,v]:sample) {
        std::cout << offset << " " << v << '\n';
        for(const auto& row:compute(v,265*729,2)) {
            for(auto x:row) std::cout<<char('0'+x);
            std::cout<<std::endl;
        }
    }
}
