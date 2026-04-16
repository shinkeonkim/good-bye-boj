/*
[10766: Trapped in the Haybales](https://www.acmicpc.net/problem/10766)

Tier: Silver 3
Category: implementation, bruteforcing, simulation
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

struct Point {
  ll size, pos;
};

vector<Point> points;

void solve() {
  cin >> N;

  forn(i, 0, N) {
    ll s, p; cin >> s >> p;
    points.push_back({s, p});
  }

  sort(all(points), [](const Point& a, const Point& b) {
    return a.pos < b.pos;
  });

  queue <pll> Q;

  ll ans = 0;

  forn(i, 1, N) {
    Q.push({i - 1, i});

    bool is_escapable = false;

    while(!Q.empty()) {
      pll cur = Q.front(); Q.pop();
      ll start = cur.first;
      ll end = cur.second;
  
      ll dis = points[end].pos - points[start].pos;
  
      bool left_open = start >= 0 && dis > points[start].size;
      bool right_open = end <= N - 1 && dis > points[end].size;

      if((left_open && start == 0) || (right_open && end == N - 1)) {
        is_escapable = true;
        break;
      }

      if(!left_open && !right_open) {
        is_escapable = false; // 로직 편의상
        break;
      }

      if(left_open && start > 0) start--;
      if(right_open && end < N - 1) end++;

      Q.push({start, end});
    }

    while(!Q.empty()) Q.pop();

    if(!is_escapable) {
      ans += points[i].pos - points[i - 1].pos;
    }
  }
  cout << ans;
}

int main() {
  ios::sync_with_stdio(0);
  cin.tie(NULL);cout.tie(NULL);
  int tc = 1; // cin >> tc;
  while(tc--) solve();
}
