#include <iostream>
#include <string>
using namespace std;
int T,a[1100];
string b[1100];
int main()
{
	cin>>T;
	for(int x=0; x<T; x++)
	{
		cin>>a[x]>>b[x];
	}
	for(int x=0; x<T; x++)
	{
		for(int y=0; y<b[x].size(); y++)
		{
			for(int z=0; z<a[x]; z++)cout<<b[x][y];
		}
		cout<<endl;
	}
}