#include <iostream>
#include <vector>
#include <map>
#include <utility>
struct Job {
    std::string word;
    std::vector<std::pair<int,int>> U,V,D;
};
std::vector<Job> jobs[3][8192];
void load(){
    int j,i;
    while(std::cin>>j>>i){
        Job job;
        std::cin>>job.word;
        for(auto *r:{&job.U,&job.V,&job.D}){
            int k;std::cin>>k;
            while(k--){int a,b;std::cin>>a>>b;r->push_back({a,b});}
        }
        jobs[j][i].push_back(job);
    }
}
