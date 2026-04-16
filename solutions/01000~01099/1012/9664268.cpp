#include <iostream>
using namespace std;
int T,M,N,K,a,b,ar[55][55],Cnt;
int dy[4]={1,-1,0,0},dx[4]={0,0,1,-1};
void Init()
{
	for(int y=0; y<N; y++) for(int x=0; x<M; x++) ar[y][x]=0;
}

void DFS(int Y,int X)
{
	//cout<<"*"<<Y<<" "<<X<<endl;
	ar[Y][X]=0;
	for(int x=0; x<4; x++)
	{
		int ny=Y+dy[x];
		int nx=X+dx[x];
		
		if(0<=ny&&ny<N&&0<=nx&&nx<M)
		{
			if(ar[ny][nx]==1)
			{
				DFS(ny,nx);
			}
		}
	}
}

int main()
{
	cin>>T;
	for(int w=0; w<T; w++)
	{
		Cnt=0;
		cin>>M>>N>>K;
		Init();	
		for(int x=0; x<K; x++)
		{
			cin>>a>>b;
			ar[b][a]=1;
		}
		for(int y=0; y<N; y++)
		{
			for(int x=0; x<M; x++)
			{
				if(ar[y][x]==1)
				{
					Cnt++;
					//cout<<"**********\n";
					DFS(y,x);
				}
			}
		}
		cout<<Cnt<<endl;
	}
}