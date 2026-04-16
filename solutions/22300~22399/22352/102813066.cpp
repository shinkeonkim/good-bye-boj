/*
[22352: 항체 인식](https://www.acmicpc.net/problem/22352)

Tier: Gold 5
Category: graphs, graph_traversal, bfs, dfs, grid_graph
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

ll before[33][33];
ll after[33][33];
ll group[33][33];

int dy[] = {-1, 1, 0, 0};
int dx[] = {0, 0, -1, 1};

void solve() {
  ll N, M;
  cin >> N >> M;

  forn(i, 0, N) {
    forn(j, 0, M) {
      cin >> before[i][j];
    }
  }

  forn(i, 0, N) {
    forn(j, 0, M) {
      cin >> after[i][j];
    }
  }

  queue <pii> Q;
  map<int, int> groupSize;
  int groupId = 0;
  
  forn(i, 0, N) {
    forn(j, 0, M) {
      if(group[i][j] > 0) continue;

      groupId++;
      groupSize[groupId] = 0;

      Q.push({i, j});
      while(!Q.empty()) {
        pii current = Q.front(); Q.pop();
        if(group[current.fi][current.se] > 0) continue;
    
        auto [y, x] = current;
        group[y][x] = groupId;
        groupSize[groupId]++;

        for(int d = 0; d < 4; d++) {
          int ny = y + dy[d];
          int nx = x + dx[d];

          if(ny < 0 || ny >= N || nx < 0 || nx >= M) continue;
          if(group[ny][nx] > 0) continue;
          if(before[ny][nx] != before[y][x]) continue;

          Q.push({ny, nx});
        }

      }
    }
  }

  int differntElementCount = 0;
  set <int> grpSet;
  set <int> afterSet;

  forn(i, 0, N) {
    forn(j, 0, M) {
      if(before[i][j] != after[i][j]) {
        grpSet.insert(group[i][j]);
        afterSet.insert(after[i][j]);
        differntElementCount++;
      }
    }
  }

  if(grpSet.size() == 0 || (grpSet.size() == 1 && afterSet.size() == 1 && differntElementCount == groupSize[*grpSet.begin()])) {
    cout << "YES";
  } else {
    cout << "NO";
  }
}

int main() {
  ios::sync_with_stdio(0);
  cin.tie(NULL);cout.tie(NULL);
  int tc = 1; // cin >> tc;
  while(tc--) solve();
  
}
