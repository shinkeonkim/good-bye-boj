#include <bits/stdc++.h>

#define for1(s,n) for(int i = s; i < n; i++)
#define foreach(k) for(auto i : k)
#define foreachj(k) for(auto j : k) 
#define pb(a) push_back(a)
#define sz(a) a.size()
#define MX 220000

using namespace std;
typedef unsigned long long ull;
typedef long long ll;
typedef vector <int> iv1;
typedef vector <vector<int> > iv2;
typedef vector <ll> llv1;
typedef vector <vector <ll> > llv2;
typedef unsigned int uint;
typedef vector <ull> ullv1;
typedef vector <vector <ull> > ullv2;


int V, E;

bool visited[MX];
bool visitedPrime[MX];
int finishTimeNode[MX];

int not_num(int num) {
  return num > V ? num - V : num + V;
}

struct two_sat {
  iv2 edge;
  iv2 edgePrime;
  iv2 scc;
  int current;

  two_sat(iv2& _edge, iv2& _edgePrime, iv2& _scc) {
    edge = _edge;
    edgePrime = _edgePrime;
    scc = _scc;

    fill(visited, visited+MX, 0);
    fill(visitedPrime, visitedPrime+MX, 0);
    fill(finishTimeNode, finishTimeNode+MX, 0);
    current = 0;
  }

  void add_edge(int a, int b) {
    if(a < 0) a = -a + V;
    if(b < 0) b = -b + V;

    edge[not_num(a)].pb(b);
    edgePrime[b].pb(not_num(a));
    edge[not_num(b)].pb(a);
    edgePrime[a].pb(not_num(b));
  }

  void set_scc() {
    for1(1, 2*V+1) {
      if(!visited[i]) {
        dfs(i);
      }
    }
    for(int t = 2*V; t >= 1; t--) {
      int r = finishTimeNode[t];
      if(!visitedPrime[r]) {
        iv1 currentScc;
        reverse_dfs(r, currentScc);
        sort(currentScc.begin(), currentScc.end());
        scc.push_back(currentScc);
      }
    }

    sort(scc.begin(), scc.end());
  }  

  void dfs(int node) {
    visited[node] = true;
    foreach(edge[node]) {
      if(!visited[i]) {
        dfs(i);
      }
    }
    finishTimeNode[++current] = node;
  }

  void reverse_dfs(int node, iv1& currentScc) {
    currentScc.pb(node);
    visitedPrime[node] = true;
    foreach(edgePrime[node]) {
      if(!visitedPrime[i]) {
        reverse_dfs(i, currentScc);
      }
    }
  }

  bool is_valid() {
    foreach(scc) {
      map<int, int> m;
      foreachj(i) {
        m[j] = 1;
        if(m.find(not_num(j)) != m.end()) {
          return false;
        }
      }
    }
    return true;
  }
};

int main() {
  ios::sync_with_stdio(0);
  cin.tie(0);
  cout.tie(0);


  while(1) {
    cin >> E >> V;

    if(V== 0 && E == 0) break;

    iv2 edge(2*V+1);
    iv2 edgePrime(2*V+1);
    iv2 scc;
    two_sat s(edge, edgePrime, scc);

    for1(0, E) {
      int a, b;
      cin >> a >> b;
      s.add_edge(a, b);
    }

    s.set_scc();

    cout << (s.is_valid() ? 1 : 0) << '\n';
  }
}