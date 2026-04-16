/*
[16926: 배열 돌리기 1](https://www.acmicpc.net/problem/16926)

Tier: Gold 5
Category: implementation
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

ll N, M, R;
llv2 ar;

ll dx[] = {0, 1, 0, -1};
ll dy[] = {1, 0, -1, 0};

void rotate(int startY, int startX, int endY, int endX) {
  int currentY = startY;
  int currentX = startX;
  int d = 0;
  int save = ar[startY][startX]; // 이게 원래 그 cell의 값

  for(int turn = 0; turn < (endY - startY + endX - startX) * 2; turn++) {
    int nxtY = currentY + dy[d];
    int nxtX = currentX + dx[d];
    
    
    if(nxtY > endY || nxtX > endX || nxtY < startY || nxtX < startX) {
      d = (d + 1) % 4;
      nxtY = currentY + dy[d];
      nxtX = currentX + dx[d];
    }
    
    // cout << currentY << " " << currentX << "-> " << nxtY << " " << nxtX << "\n";
  
    int tmp = ar[nxtY][nxtX];
    ar[nxtY][nxtX] = save;
    save = tmp;

    currentY = nxtY;
    currentX = nxtX;
  }
}

void solve() {
  cin >> N >> M >> R;

  ar = llv2(N, llv1(M, 0));

  forn(i, 0, N) {
    forn(j, 0, M) {
      cin >> ar[i][j];
    }
  }

  forn(i, 0, min(N, M) / 2) {
    forn(r, 0, R) {
      // Naive 하게 모두 돌려도 가능한 조건, 범위가 크면, Mod 연산 활용 필요
      rotate(i, i, N - i - 1, M - i - 1);
    }
  }

  forn(i, 0, N) {
    forn(j, 0, M) {
      cout << ar[i][j] << " ";
    }
    cout << "\n";
  }
}

int main() {
  ios::sync_with_stdio(0);
  cin.tie(NULL);cout.tie(NULL);
  int tc = 1; // cin >> tc;
  while(tc--) solve();
}
