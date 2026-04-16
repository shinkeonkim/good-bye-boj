#include <iostream>
#include <cstdio>
#include <vector>
#include <algorithm>
using namespace std;
int N,K,A,q[110000];
vector <int> V;
int main()
{
	cin>>N;
	for(int x=0; x<N; x++)
	{
		cin>>A;
		V.push_back(A);
	}
	sort(V.begin(),V.end());
	cin>>K;
	for(int x=0; x<K; x++) cin>>q[x];
	
	for(int x=0; x<K; x++)
	{
		printf("%d\n",binary_search(V.begin(),V.end(),q[x]));
	}
}