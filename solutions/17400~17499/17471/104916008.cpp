/*
[17471: 게리맨더링](https://www.acmicpc.net/problem/17471)

Tier: Gold 3
Category: math, graphs, bruteforcing, graph_traversal, combinatorics, bfs, bitmask, dfs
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
llv1 population;
llv1 groups;
llv1 edges[22];
ll ans = INF; // 두 그룹의 인구수 합 차이의 최솟값

bool bfs(int primary, int group) {
  queue<int> q;
  q.push(primary);
  vector<bool> visited(N + 1, false);
  visited[primary] = true;

  while(!q.empty()) {
    int curr = q.front(); q.pop();

    for(int next : edges[curr]) {
      if(groups[next] != group || visited[next]) continue;

      visited[next] = true;
      q.push(next);
    }
  }

  for(int i = 1; i <= N; i++) {
    if(groups[i] == group && !visited[i]) return false;
  }

  return true;
}

void process_answer() {
  // 그룹의 개수가 2개가 아니라면 early return
  int primary_a = 0, primary_b = 0;
  ll sum_a = 0, sum_b = 0;
  for(int i = 1; i <= N; i++) {
    if(groups[i] == 0) {
      primary_a = i;
      sum_a += population[i];
    } else {
      primary_b = i;
      sum_b += population[i];
    }
  }

  if(primary_a == 0 || primary_b == 0) return;

  // 두 그룹이 각각 모든 노드가 서로 연결되어있는가?
  if(!bfs(primary_a, 0) || !bfs(primary_b, 1)) return;

  // DEBUG 출력
  // for(auto i : groups) cout << i << " ";
  // cout << "\n";
  // cout << sum_a << " " << sum_b << "\n";

  // 두 그룹의 인구수 합 차이 계산
  ans = min(ans, abs(sum_a - sum_b));
}

void dfs(int idx) {
  if(idx > N) return;
  
  if(idx == N) {
    for(int i = 0; i < 2; i++) {
      groups[idx] = i;
      process_answer();
    }

    return;
  }

  for(int i = 0; i < 2; i++) {
    groups[idx] = i;

    dfs(idx + 1);
  }
}

void solve() {
  cin >> N;
  population.resize(N + 1);
  groups.resize(N + 1);

  for(int i = 1; i <= N; i++) cin >> population[i];

  for(int i = 1; i <= N; i++) {
    ll k, x; cin >> k;

    for(int j = 0; j < k; j++) {
      cin >> x;

      edges[i].push_back(x);
    }
  }

  dfs(1);

  if(ans == INF) ans = -1;

  cout << ans << "\n";
}

int main() {
  ios::sync_with_stdio(0);
  cin.tie(NULL);cout.tie(NULL);
  int tc = 1; // cin >> tc;
  while(tc--) solve();
  
}
