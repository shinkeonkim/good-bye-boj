#include <iostream>
#include <queue>
#include <stack>
#include <string>
using namespace std;
stack <char> stk;
int N,Cnt;
string a[110];
int main()
{
	cin>>N;
	for(int x=0; x<N; x++) cin>>a[x];
	for(int x=0; x<N; x++)
	{
		bool check=true;
		int Cnta=0,Cntb=0;
		for(int y=0; y<a[x].length(); y++)
		{
			if(a[x][y]=='A') Cnta++;
			if(a[x][y]=='B') Cntb++;
		}
		if(Cnta%2==1||Cntb%2==1) check=false;
		Cnta=0;
		Cntb=0;
		for(int y=0; y<a[x].length(); y++)
		{
			if(!stk.empty())
			{
				if(stk.top()==a[x][y])
				{
					stk.pop();
				}
				else
				{
					//cout<<x<<" "<<y<<endl;
					stk.push(a[x][y]);
				}
			}
			else stk.push(a[x][y]);
		}
		if(check&&stk.empty()) Cnt++;
		while(!stk.empty()) stk.pop();
	}
	cout<<Cnt;
}