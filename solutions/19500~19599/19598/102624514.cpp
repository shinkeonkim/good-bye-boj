/*
[19598: 최소 회의실 개수](https://www.acmicpc.net/problem/19598)

Tier: Gold 5
Category: data_structures, greedy, sorting, sweeping, priority_queue
*/


#include <bits/stdc++.h>

using namespace std;

#define forn(i, s, e) for(int (i)=s; (i) < e; (i)++)
#define forEach(i, k) for(auto (i) : k)
#define sz(vct) vct.size()
#define all(vct) vct.begin(), vct.end()
#define sortv(vct) sort(vct.begin(), vct.end())
#define uniq(vct) sort(all(vct));vct.erase(unique(all(vct)), vct.end())
#define fi first
#define se second
#define INF (1ll << 60ll)

typedef unsigned long long ull;
typedef long long ll;
typedef ll llint;
typedef unsigned int uint;
typedef unsigned long long int ull;
typedef ull ullint;

typedef pair<int, int> pii;
typedef pair<ll, ll> pll;
typedef pair<double, double> pdd;
typedef pair<double, int> pdi;
typedef pair<string, string> pss;

typedef vector<int> iv1;
typedef vector<iv1> iv2;
typedef vector<ll> llv1;
typedef vector<llv1> llv2;

typedef vector<pii> piiv1;
typedef vector<piiv1> piiv2;
typedef vector<pll> pllv1;
typedef vector<pllv1> pllv2;
typedef vector<pdd> pddv1;
typedef vector<pddv1> pddv2;

const double EPS = 1e-8;
const double PI = acos(-1);

template<typename T>
T sq(T x) { return x * x; }

int sign(ll x) { return x < 0 ? -1 : x > 0 ? 1 : 0; }
int sign(int x) { return x < 0 ? -1 : x > 0 ? 1 : 0; }
int sign(double x) { return abs(x) < EPS ? 0 : x < 0 ? -1 : 1; }

ll N;
pllv1 ar;
ll ans;
llv1 values;

struct Compare {
  bool operator()(const pll& a, const pll& b) const {
    return a.first < b.first;
  }
};

void solve() {
  cin >> N; 
  forn(i, 0, N) {
    pll a, b;

    cin >> a.first >> b.first;
    a.second = 1;
    b.second = -1;

    ar.push_back(a);
    ar.push_back(b);
  }

  sort(ar.begin(), ar.end(), Compare());

  // forEach(k, ar) cout << k.first << " " << k.second << " | ";
  // cout << "\n";

  int i = 0;
  int prev = -1;
  ll stk = 0;

  while(i < 2 * N) {
    prev = ar[i].first;

    int j = i;

    while(j < 2 * N && prev == ar[j].first) {
      stk += ar[j].second;
      j++;
    }
    
    // cout << i << " " << stk << "\n";
    i = j;


    ans = max(ans, stk);
  }

  cout << ans;
}

int main() {
  ios::sync_with_stdio(0);
  cin.tie(NULL);cout.tie(NULL);
  int tc = 1; // cin >> tc;
  while(tc--) solve();
}
