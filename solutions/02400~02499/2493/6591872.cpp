#include <iostream>
#include <stack>
using namespace std;
int n,ar[510000],check[510000];
stack <int> stk1;
stack <int> stk2;
int main()
{
	cin>>n;
	for(int x=1; x<=n; x++)cin>>ar[x];
	for(int x=n; x>0; x--)
	{
		if(stk1.empty())
		{
			stk1.push(ar[x]);
			stk2.push(x);
		}
		else
		{
			while(!stk1.empty()&&stk1.top()<ar[x])
			{
				check[stk2.top()]=x;
				stk2.pop();
				stk1.pop();
			}
			stk1.push(ar[x]);
			stk2.push(x);
		}
	}
	for(int x=1; x<=n; x++)cout<<check[x]<<" ";
}