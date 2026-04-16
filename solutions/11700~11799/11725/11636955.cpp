#include <iostream>
#include <vector>
#include <queue>
#include <cstdio>
using namespace std;
vector < vector<int> > V(110000);
int N,A,B,check[110000];
queue <int> que;
int main()
{
	scanf("%d",&N);
	for(int x=1; x<N; x++)
	{
		scanf("%d %d",&A,&B);
		V[A].push_back(B);
		V[B].push_back(A);
	}
	check[1]=1;
	que.push(1);
	while(!que.empty())
	{
		int X=que.front();
		que.pop();
		for(int x=0; x<V[X].size(); x++)
		{
			if(check[V[X][x]]==0)
			{
				check[V[X][x]]=X;
				que.push(V[X][x]);	
			}
		}
	}
	for(int x=2; x<=N; x++) printf("%d\n",check[x]);
}