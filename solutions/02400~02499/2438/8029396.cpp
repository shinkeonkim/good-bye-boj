#include <iostream>
using namespace std;
int N;
int main()
{
	cin>>N;
	for(int y=0;y<N;y++)
	{
		for(int x=0; x<=y; x++)
		{
			cout<<"*";
		}
		cout<<endl;
	}
}