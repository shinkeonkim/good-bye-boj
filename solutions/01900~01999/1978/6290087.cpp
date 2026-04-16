#include <iostream>
using namespace std;
int ar[1001],n,x,Cnt;
int main()
{
	cin>>n;
	for(int y=2; y<1001; y++)ar[y]=y;
	for(int y=2; y<1001; y++)
	{
		if(ar[y]==y)
		{
			for(int z=y+y; z<1001; z+=y)ar[z]=0;
		}
	}
	for(int y=0; y<n; y++)
	{
		cin>>x;
		if(ar[x]==x) Cnt++;
	}
	cout<<Cnt;
}