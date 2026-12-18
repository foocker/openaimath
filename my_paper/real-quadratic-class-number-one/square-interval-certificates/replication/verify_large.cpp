// Standalone verifier for the large rows of square-interval certificates.
// No search code, class numbers, auxiliary tables or precomputed L values.
// clang++ -std=c++17 -O3 -Wall -Wextra -pthread verify_square_intervals.cpp -o verify
// verify square-intervals.csv 6
#include <algorithm>
#include <atomic>
#include <charconv>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>
#include <string_view>
#include <thread>
#include <vector>
using namespace std;
using U=uint64_t;
using W=__uint128_t;
constexpr U S=U(1)<<48;
constexpr unsigned maximum=1000000;
static void check(bool ok,unsigned n,const char* why) {
    if (!ok) throw runtime_error("n="+to_string(n)+": "+why);
}
struct Info {
    U d;
    unsigned cut;
};
static vector<unsigned> trial;
struct Table {
    vector<U> weights[2];
    U budget[2]{};
    void populate(unsigned N) {
        for (unsigned j=0;j<=1;++j) weights[j].resize(N/2);
        // Compute directly floor(2^48 (N-t)^2 / (N^2 t)), over *all* t.
        // Group t by odd part. The first term dominates the alternating tail.
        for (unsigned t=1;t<N;++t) if (t%3) {
            unsigned e=__builtin_ctz(t), m=t>>e;
            U w=U(W(S)*(N-t)*(N-t)/(W(t)*N*N));
            weights[0][m/2]+=w;
            if (e%2==0) weights[1][m/2]+=w;
            else {
                check(weights[1][m/2]>=w,N,"weight pairing");
                weights[1][m/2]-=w;
            }
        }
        for (unsigned j=0;j<=1;++j)
            for (U w:weights[j]) budget[j]+=w;
    }
};
static Table tables[23];
// Compute (a/b) by binary reciprocity, for odd positive b.
static int jacobi(U a, U b) {
    int s=1;
    a%=b;
    while (a>0) {
        while (!(a%2)) {
            a/=2;
            if (b%8==3 || b%8==5) s=-s;
        }
        if (a%4==3 && b%4==3) s=-s;
        swap(a,b);
        a%=b;
    }
    return b==1 ? s:0;
}
static U num(string_view& line) {
    U v=0;
    auto p=from_chars(line.data(),line.data()+line.size(),v);
    check(p.ec==errc{},0,"CSV number");
    line.remove_prefix(p.ptr-line.data());
    if (!line.empty()) {
        check(line.front()==',',0,"CSV separator");
        line.remove_prefix(1);
    }
    return v;
}
static void verify(unsigned n,Info rec) {
    const U D=rec.d, p=D/3, end=U(n+1)*(n+1);
    check(U(n)*n<D && D<end && D==3*p && p%4==3,n,"shape");
    for (unsigned a:trial) {
        if (U(a)*a>p) break;
        check(p%a!=0,n,"primality");
    }
    unsigned k=0;
    while ((1u<<k)<4*(n+1)) ++k;
    unsigned N=1u<<k;
    check(N<=p && rec.cut>1 && rec.cut<=N,n,"cut");
    unsigned minus_two=D%8==5;
    auto& tab=tables[k];
    U budget=tab.budget[minus_two]+N+(n+1)*(S/N);
    // Independent character route: (m/3)(m/p), by reciprocity at p.
    for (unsigned m=1;m<rec.cut;m+=2) if (m%3) {
        int sign=(m%3==1?1:-1)*(m%4==1?1:-1)*jacobi(p,m);
        check(sign!=0,n,"character");
        if (sign<0) {
            U sub=2*tab.weights[minus_two][m/2];
            check(budget>=sub,n,"upper bound");
            budget-=sub;
        }
    }
    W floorbits=(W(n+1)*budget*100+W(828)*S-1)/(W(828)*S);
    check(floorbits<100000000,n,"threshold");
    auto need=unsigned(floorbits)+1;
    // Independent lower enclosure. Keep at least 48 significant bits on
    // the largest of the two terms, with 128-bit intermediate products.
    U q=1,b=0, prev=0, current=1;
    unsigned power=0;
    for (unsigned step=1;step<=2*need+40;++step) {
        U digit=(n+b)/q;
        check(digit && digit<=2*n,n,"continued fraction digit");
        W u=current, v=W(current)*digit+prev;
        if (v>=(W(1)<<76)) { v>>=26; u>>=26; power+=26; }
        if (v>=(W(1)<<63)) { v>>=14; u>>=14; power+=14; }
        check(v>0 && v<(W(1)<<63),n,"mantissa");
        current=U(v); prev=U(u);
        if (power+63-__builtin_clzll(current)>=need) return;
        U t=digit*q-b;
        check(t>0 && t<=n,n,"continued fraction offset");
        U z=D-t*t;
        U next=z/q;
        check(next && next*q==z,n,"complete quotient");
        // If q=3 the unreduced numerator is twice the convergent's.
        // Testing the smaller numerator is a sufficient, conservative test.
        check(next!=12 && next!=3,n,"early solution");
        q=next; b=t;
    }
    throw runtime_error("continued fraction iteration limit");
}
int main(int argc,char** argv) {
    if (argc!=3) { cerr<<"Usage: verify square-intervals.csv workers\n";return 2; }
    const int workers=stoi(argv[2]);
    check(1<=workers && workers<=20,0,"worker count");
    const unsigned limit=600000;
    vector<bool> good(limit+1,true);
    for (unsigned a=2;a<=limit;++a) if (good[a]) {
        trial.push_back(a);
        if (U(a)*a<=limit)
            for (unsigned t=a*a;t<=limit;t+=a) good[t]=false;
    }
    for (unsigned k=9;k<=22;++k) tables[k].populate(1u<<k);
    vector<Info> records(maximum+1);
    ifstream in(argv[1],ios::binary);
    string s;
    check(bool(getline(in,s)),0,"data");
    bool large=s=="n,D,p,N,odd_cut,scaled_upper,need_bits,steps,lower_bits";
    check(large || s=="n,D,odd_cut",0,"header");
    for (unsigned n=64;n<=maximum;++n) {
        check(bool(getline(in,s)),n,"row");
        string_view line(s);
        check(num(line)==n,n,"index");
        U d=num(line);
        if (large) { num(line); num(line); }
        U cut=num(line);
        check(cut<=1u<<22 && (large || line.empty()),n,"odd cutoff");
        records[n]={d,unsigned(cut)};
    }
    check(!getline(in,s),0,"trailing row");
    atomic<unsigned> cursor(64);
    vector<thread> tasks;
    for (int i=0;i<workers;++i) tasks.emplace_back([&](){
        for (;;) {
            unsigned n=cursor.fetch_add(1);
            if (n>maximum) return;
            verify(n,records[n]);
        }
    });
    for (auto& t:tasks) t.join();
    cout<<"Verified all "<<maximum-63<<" intervals for 64 <= n <= "<<maximum<<".\n";
}
