#include <iostream>
using namespace std;
int N,ar[1100]={0,1,2};
int main()
{
	cin>>N;
	for(int x=3; x<=N; x++)
	{
		ar[x]=(ar[x-1]+ar[x-2])%10007;
	}
	cout<<ar[N];
}