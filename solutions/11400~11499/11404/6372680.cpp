#include <iostream>
using namespace std;
int N,K,ar[110][110];
int main()
{
	scanf("%d %d",&N,&K);
	for(int y=1; y<=N; y++)
		for(int x=1; x<=N; x++)
			ar[y][x]=9999999;
			
	for(int x=1; x<=K; x++)
	{
		int a,b,c;
		scanf("%d %d %d",&a,&b,&c);
		if(ar[a][b]>c) ar[a][b]=c;
	}
	
	for(int k=1; k<=N; k++)
	for(int y=1; y<=N; y++)
	for(int x=1; x<=N; x++)
	{
		if(ar[y][x]>ar[y][k]+ar[k][x])
		ar[y][x]=ar[y][k]+ar[k][x];
	}
	
	for(int y=1;y<=N; y++)
	{
		for(int x=1; x<=N;x++)
		{
			if(y==x)printf("0 ");
			else if(ar[y][x]==9999999) printf("0 ");
			else printf("%d ",ar[y][x]);
		}printf("\n");
	}
	
}