#include<iostream>
#include<queue>
using namespace std;
struct st1
{
	int X,Y,N;	
};
int ar[3100][3100],n,m,Max,Cnt;
st1 B;
queue <st1> qu;
int main()
{
	scanf("%d %d",&m,&n); //m 가로 n 세로 
	for(int y=0; y<n; y++)
	{
		for(int x=0; x<m; x++)
		{
			scanf("%d",&ar[y][x]);
			if(ar[y][x]==0) ar[y][x]=2;
			if(ar[y][x]==1)
			{
				st1 Z;
				Z.X=x;
				Z.Y=y;
				Z.N=0;
				if(Z.N>Max) Max=Z.N;
				qu.push(Z);	
			}
		}
	}
	while(!qu.empty())
	{
		st1 A;
		A=qu.front();
		
		if(A.X+1<m)
		{
			B.X=A.X+1;
			B.Y=A.Y;
			B.N=A.N+1;
			if(ar[B.Y][B.X]==2)
			{
				if(Max<B.N)Max=B.N;
				ar[B.Y][B.X]=1;
				qu.push(B);
			}
		}
		if(A.X-1>-1)
		{
			if(ar[A.Y][A.X-1]==2)
			{
				B.X=A.X-1;
				B.Y=A.Y;
				B.N=A.N+1;
				if(Max<B.N)Max=B.N;
				ar[B.Y][B.X]=1;
				qu.push(B);
			}
			
		}
		if(A.Y+1<n)
		{
			if(ar[A.Y+1][A.X]==2)
			{
				B.X=A.X;
				B.Y=A.Y+1;
				B.N=A.N+1;
				if(Max<B.N)Max=B.N;
				ar[B.Y][B.X]=1;
				qu.push(B);
			}
		}
		if(A.Y-1>-1)
		{
			if(ar[A.Y-1][A.X]==2)
			{
				B.X=A.X;
				B.Y=A.Y-1;
				B.N=A.N+1;
				if(Max<B.N)Max=B.N;
				ar[B.Y][B.X]=1;
				qu.push(B);
			}
		} 
		qu.pop();
	}
	for(int y=0; y<n; y++)
	{
		for(int x=0; x<m; x++)
		{
			if(ar[y][x]==2)
			{
				Cnt++;
			}
		}
	}
	if(Cnt==0)printf("%d",Max); 
	else printf("-1");
}

