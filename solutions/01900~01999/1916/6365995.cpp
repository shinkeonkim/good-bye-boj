#include <iostream>
#include <vector>
using namespace std;
struct st1
{
	int n,c;	
};
int N,M,Start,End,check[2000],minc[2000];
vector<st1> cost[2000];
int A,B,C;
st1 ZZ;
int main()
{
	scanf("%d %d",&N,&M);
	
	for(int x=1; x<=M; x++)
	{
		scanf("%d %d %d",&A,&B,&C);
		ZZ.n=B; ZZ.c=C;
		cost[A].push_back(ZZ);
	}
	
	scanf("%d %d",&Start,&End);
	
	for(int x=1; x<=N; x++) minc[x]=999999999;
	minc[Start]=0;
	
	for(int x=1; x<=N; x++)
	{
		int S=0,Min=999999999;
		
		for(int y=1; y<=N; y++)
		{
			if(check[y]==0&&Min>minc[y])
			{
				Min=minc[y];
				S=y;
			}
		}
		for(int y=0; y<cost[S].size(); y++)
		{
			if(minc[cost[S][y].n]>minc[S]+cost[S][y].c) 
			{
				minc[cost[S][y].n]=minc[S]+cost[S][y].c;
			}
		}
		check[S]=1;
		
	}
	printf("%d",minc[End]);
}
