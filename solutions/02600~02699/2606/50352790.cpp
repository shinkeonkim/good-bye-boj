#include <bits/stdc++.h>

using namespace std;

int V, E, a, b, ans;
int ar[110][110];
bool check[110];

void dfs(int here) {
  check[here] = true;

  for(int there = 1; there <= V; there++) {
    if(ar[here][there] && !check[there]) {
      dfs(there);
    }
  }
}

int main() {
  ios::sync_with_stdio(0);
  cin.tie(0);
  cout.tie(0);

  cin >> V >> E;

  for(int i = 0; i < E; i++) {
    cin >> a >> b;
    ar[a][b] = 1;
    ar[b][a] = 1;
  }

  dfs(1);

  for(int i = 2; i <= V; i++) {
    if(check[i]) ans++;
  }

  cout << ans;
}
