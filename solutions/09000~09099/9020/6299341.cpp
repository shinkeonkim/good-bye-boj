#include<iostream>
using namespace std;
int ar[10001],T;
int main()
{
	cin>>T;
	for(int x=2; x<10001; x++)ar[x]=x;
	for(int x=2; x<10001; x++)
	{
		if(ar[x]==x)
		{
			for(int y= x+x; y<10001; y+=x)
			{
				ar[y]=0;
			}
		}
	}
	
	for(int x=0; x<T; x++)
	{
		int a,b,c;
		cin>>a;
		for(int y=2; y<=a/2; y++)
		{
			if(ar[y]==y&&ar[a-y]==a-y)
			{
				b=y; c=a-y;
			}
		}
		cout<<b<<" "<<c<<endl;
	}
}