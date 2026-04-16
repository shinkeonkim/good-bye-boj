#include <iostream>
#include <cmath>
using namespace std;
int N,ar[11000],DP[11000];
int main()
{
	cin>>N;
	for(int x=1; x<=N; x++) cin>>ar[x];
	DP[1]=ar[1];
	DP[2]=ar[1]+ar[2];
	for(int x=3; x<=N; x++)
	{
		DP[x]=max(DP[x-1],max(DP[x-2]+ar[x],DP[x-3]+ar[x]+ar[x-1]));
	}
	cout<<DP[N];
}