#include <iostream>
#include <algorithm>
using namespace std;
int N,ar[330],DP[330][5];
int main()
{
	cin>>N;
	for(int x=1; x<=N; x++)cin>>ar[x];
	DP[1][0]=ar[1];
	DP[1][1]=ar[1];
	for(int x=2; x<=N; x++)
	{
		DP[x][0]=ar[x]+max(DP[x-2][0],DP[x-2][1]);
		DP[x][1]=ar[x]+DP[x-1][0];
	}
	cout<<max(DP[N][0],DP[N][1]);
}