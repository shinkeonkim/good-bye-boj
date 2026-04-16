#include <bits/stdc++.h>

using namespace std;
typedef unsigned long long ull;
typedef long long ll;
typedef vector <int> iv1;
typedef vector <vector<int> > iv2;
typedef vector <ll> llv1;
typedef unsigned int uint;
typedef vector <ull> ullv1;
typedef vector <vector <ull> > ullv2;

int V, E, ans;
// v는 vertex의 약어로 자주 사용하는 변수명입니다.
// e는 edge의 약어로 자주 사용하는 변수명입니다.
int a, b;
int arr[110][110]; // 인접 행렬
int chk[110]; // i번째 정점(노드)에 방문을 했는지를 저장하는 배열

void dfs(int node) {
  chk[node] = 1;

  for(int i = 1; i <= V; i++) {
    if(arr[node][i] && not chk[i]) {
      dfs(i);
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

    arr[a][b] = 1;
    arr[b][a] = 1;
  }

  dfs(1);

  for(int i = 2; i <= V; i++) {
    if(chk[i]) ans++;
  }

  cout << ans;
}
