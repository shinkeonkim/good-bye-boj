#include <iostream>
#include <string>
using namespace std;
int T,A,B;
string a;
int main()
{
	cin>>T;
	for(int w=0; w<T; w++)
	{
		B=0;
		A=0;
		cin>>a;
		for(int x=0; x<a.length(); x++)
		{
			if(a[x]=='O')
			{
				A++;
				B+=A;
			}
			else if(a[x]=='X')
			{
				A=0;
			}
			//cout<<A<<" ";
		}
		//cout<<endl;
		
		cout<<B<<endl;
	}
}