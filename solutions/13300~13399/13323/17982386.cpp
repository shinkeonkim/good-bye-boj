#include <iostream>
#include <queue>
using namespace std;
typedef long long ll;
int N,m;
ll ans;
priority_queue <int, vector<int>, less<int>> Q;
int main() {
    cin >> N;
    for(int x = 0; x<N; x++) {
        cin >> m;
        Q.push(m-x);
        //이 케이스에 들어간다는 것은 기존 수열에 변조가 필요하다는 것
        if(!Q.empty() && Q.top() > m-x) { 
            ans += Q.top()-m + x;
            Q.pop();
            Q.push(m-x);
        }
    }
    cout<<ans;
}
// m   5 4 3 2 1
// x   0 1 2 3 4
// m-x 5 3 1 -1 -3
// top 5 
// sum time
//       2 2 4 4

// pq status
// 5
// 3 3
// 3 1 1
// 1 1 -1 -1
