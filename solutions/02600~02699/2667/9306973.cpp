#include <iostream>
#include <algorithm>
#include <cstdio>
using namespace std;
int N,map[30][30],Cnt,Cnt2,ar[3000];
int DFS(int y, int x)
{
	Cnt2++;
	map[y][x]=0;
	if(map[y-1][x]==1)
	{
		DFS(y-1,x);
	}
	if(map[y][x-1]==1)
	{
		DFS(y,x-1);
	}
	if(map[y][x+1]==1)
	{
		DFS(y,x+1);
	}
	if(map[y+1][x]==1)
	{
		DFS(y+1,x);
	}
}
int main()
{
	cin>>N;
	for(int x=1; x<=N; x++)
	{
		for(int y=1; y<=N; y++)
		{
			scanf("%1d",&map[x][y]);
		}
	}
	for(int y=1; y<=N; y++)
	{
		for(int x=1; x<=N; x++)
		{
			if(map[y][x]==1)
			{
				Cnt2=0;
				DFS(y,x);
				ar[Cnt++]=Cnt2;
			}
		}
	}
	sort(ar,ar+Cnt);
	cout<<Cnt<<endl;
	for(int x=0; x<Cnt; x++) cout<<ar[x]<<endl;
}