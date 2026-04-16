#include <bits/stdc++.h>

#define for1(s,n) for(int i = s; i < n; i++)
#define for1j(s,n) for(int j = s; j < n; j++)
#define foreach(k) for(auto i : k)
#define foreachj(k) for(auto j : k)
#define pb(a) push_back(a)
#define sz(a) a.size()

using namespace std;
typedef unsigned long long ull;
typedef long long ll;
typedef vector <int> iv1;
typedef vector <vector<int> > iv2;
typedef vector <ll> llv1;
typedef unsigned int uint;
typedef vector <ull> ullv1;
typedef vector <vector <ull> > ullv2;


struct st{
  ll to;
  ll cost;
};

ll N, M, a, b, c, ans;
ll D[1100];
ll track[1100];
vector<st> edges[1100];
vector<ll> nodes;

void dfs(ll crt, ll cost, ll from) {
  if(D[crt] >= cost) return;


  if(crt == 1 && from != -1) {
    if(ans < cost) {
      ans = cost;
      nodes.clear();
      int c = 1;

      while(c != from) {
        nodes.push_back(c);
        c = track[c];
      }
      nodes.push_back(from);
      nodes.push_back(1);
    }
    return;
  }


  D[crt] = cost;
  if(from != -1) {
    track[from] = crt;
  }

  for(st edge : edges[crt]) {
    if(D[edge.to] < edge.cost + cost) {
      dfs(edge.to, edge.cost + cost, crt);
    }
  }
}

int main() {
  ios::sync_with_stdio(0);cin.tie(0);cout.tie(0);
  cin >> N >> M;

  fill(D, D+N+1, -1);

  for1(0, M) {
    cin >> a >> b >> c;

    edges[a].push_back({ b, c });
  }

  dfs(1, 0, -1);

  cout << ans << "\n";
  for(auto i : nodes) cout << i << " ";
}