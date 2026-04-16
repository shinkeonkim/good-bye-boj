/*
[3665: 최종 순위](https://www.acmicpc.net/problem/3665)

Tier: Gold 1
Category: graphs, dag, topological_sorting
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

struct TopologicalSort {
  // 1-index

  int n;
  iv1 in_degree;
  iv2 graph;
  iv1 result;

  TopologicalSort(int n) : n(n) {
    in_degree.resize(n + 1, 0);
    graph.resize(n + 1);
  }

  void addEdge(int s, int e) {
    graph[s].push_back(e);
    in_degree[e]++;
  }

  void run() {
    queue<int> q;
    result.clear();

    forn(i, 1, n+1) {
      if(in_degree[i] == 0) q.push(i);
    }
    while(!q.empty()) {
      int here = q.front(); q.pop();
      result.push_back(here);

      forn(i, 0, sz(graph[here])) {
        int there = graph[here][i];

        if(--in_degree[there]==0) q.push(there);
      }
    }
  }
};


void solve() {
  ll n, m;
  cin >> n;

  ll ar[550];
  map<pll, bool> inverted;

  TopologicalSort ts(n);

  forn(i, 0, n) {
    cin >> ar[i];
  }

  cin >> m; // inversion 개수

  forn(i, 0, m) {
    ll a, b;
    cin >> a >> b;
    inverted[{a, b}] = true;
    inverted[{b, a}] = true;
  }

  forn(i, 0, n) {
    forn(j, i + 1, n) {
      ll prev = ar[i];
      ll nxt = ar[j];

      if(inverted.find({prev, nxt}) != inverted.end()) {
        ts.addEdge(nxt, prev);
      } else {
        ts.addEdge(prev, nxt);
      }
    }
  }

  ts.run();

  if (ts.result.size() != n) {
    cout << "IMPOSSIBLE\n";
    return;
  }

  forEach(i, ts.result) {
    cout << i << " ";
  }
  cout << "\n";
}

int main() {
  ios::sync_with_stdio(0);
  cin.tie(NULL);cout.tie(NULL);
  int tc = 1; cin >> tc;
  while(tc--) solve();
}
