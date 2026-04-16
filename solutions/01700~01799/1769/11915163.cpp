#include <iostream>
#include <string>
using namespace std;
string X;
int K,Cnt;
int main()
{
	cin>>X;
	if(X.size()<2)
	{
		cout<<Cnt<<endl;
		if((X[0]-'0')%3==0) cout<<"YES";
		else cout<<"NO";
	}
	else
	{
		Cnt=1;
		for(int x=0; x<X.length(); x++) K+=X[x]-'0';
		
		while(K>9)
		{
			Cnt++;
			int A=0;
			while(K>0)
			{
				A+=K%10;
				K/=10;
			}
			K=A;
		}
		cout<<Cnt<<endl;
		if(K%3==0) cout<<"YES";
		else cout<<"NO";
	}
}