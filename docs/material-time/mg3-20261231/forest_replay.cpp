// Independent short-period audit: enumerate complete columns recursively.
// Coefficients by all cut sets of the cycle (rooted spanning forests).
// g++ -O3 -std=c++20 forest_replay.cpp -o forest_replay
#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <string>
#include <vector>

using namespace std;
constexpr int MAXN = 12;
using Label = array<int,3>;
using Poly = array<int64_t,MAXN+1>;
struct Row {
    Poly coefficients{};
    string canonical;
    string word;
};
int n;
vector<Row> rows;
vector<int> lookup;
array<int,1<<MAXN> root_count;
array<int64_t,MAXN+2> counts;
int64_t nontrivial;
array<Label,3> used;
array<string,MAXN+2> first;
constexpr int stiffness[] = {1,4,25};

Row evaluate(string word){
    Row result{};
    result.word=word;
    result.canonical=word;
    string copy=word;
    for(int dir=0;dir<2;dir++){
        for(int i=0;i<n;i++){
            rotate(copy.begin(),copy.begin()+1,copy.end());
            result.canonical=min(result.canonical,copy);
        }
        reverse(copy.begin(),copy.end());
    }
    // A forest with k deleted edges has k components. Choose one root
    // in each component and weight each kept bond by its stiffness.
    array<int64_t,1<<MAXN> prod{};
    prod[0]=1;
    const unsigned full=(1U<<n)-1;
    for(unsigned kept=0;kept<full;kept++){
        if(kept){
            int i=countr_zero(kept);
            prod[kept]=prod[kept&(kept-1)]*stiffness[word[i]-'0'];
        }
        unsigned cut=full^kept;
        result.coefficients[popcount(cut)] += prod[kept]*root_count[cut];
    }
    return result;
}

void generate_words(string word,int id,Label tally) {
    if(int(word.size())==n){
        lookup[id]=int(rows.size());
        rows.push_back(evaluate(word));
        return;
    }
    for(int a=0;a<3;a++) if(tally[a]<n/3){
        tally[a]++;
        generate_words(word+char('0'+a),3*id+a,tally);
        tally[a]--;
    }
}

void enumerate(int depth, Label id){
    if(depth==n){
        const Row &A=rows.at(lookup.at(id[0]));
        const Row &B=rows.at(lookup.at(id[1]));
        const Row &C=rows.at(lookup.at(id[2]));
        int k=1;
        while(k<=n && A.coefficients[k]==B.coefficients[k] &&
              B.coefficients[k]==C.coefficients[k]) k++;
        if(k>n && (A.canonical!=B.canonical || A.canonical!=C.canonical)) nontrivial++;
        counts.at(k)++;
        if(first[k].empty()) first[k]=A.word+" "+B.word+" "+C.word;
        return;
    }
    Label perm{0,1,2};
    do{
        if(used[0][perm[0]]>=n/3 || used[1][perm[1]]>=n/3 ||
           used[2][perm[2]]>=n/3) continue;
        Label next{};
        for(int i=0;i<3;i++){used[i][perm[i]]++; next[i]=3*id[i]+perm[i];}
        enumerate(depth+1,next);
        for(int i=0;i<3;i++) used[i][perm[i]]--;
    }while(next_permutation(perm.begin(),perm.end()));
}

int main(){
    for(n=3;n<=MAXN;n+=3){
        const unsigned full=(1U<<n)-1;
        for(unsigned cut=1;cut<=full;cut++){
            int left=countr_zero(cut), prev=left, ways=1;
            for(int i=left+1;i<n;i++) if(cut&(1U<<i)){
                ways*=i-prev;
                prev=i;
            }
            root_count[cut]=ways*(n+left-prev);
        }
        int possible=1;
        for(int i=0;i<n;i++) possible*=3;
        lookup.assign(possible,-1);
        rows.clear(); counts.fill(0); nontrivial=0; first.fill("");
        generate_words("",0,{});
        enumerate(0,{});
        cout<<"n "<<n<<" balanced rows "<<rows.size()<<" triples "
            <<accumulate(counts.begin(),counts.end(),int64_t(0))
            <<" equal non-dihedral "<<nontrivial<<'\n';
        for(int k=1;k<=n+1;k++) if(counts[k])
            cout<<(k>n?"equal":"split k="+to_string(k))<<" count "<<counts[k]
                <<" first "<<first[k]<<'\n';
    }
}
