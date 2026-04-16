#include <iostream>
#include <stack>
#include <queue>
using namespace std;

int N,target,ar[110000];
stack <int> stk;
queue <char> que;
int main()
{
	cin>>N;
	for(int x=0; x<N; x++) cin>>ar[x];
	
	for(int x=1; x<=N; x++)
	{
		if(ar[target]==x&&target<N)
		{
			target++;
			que.push('+');
			que.push('-');
		}
		else 
		{
			stk.push(x);
			que.push('+');
		}
		while(!stk.empty()&&stk.top()==ar[target]&&target<N)
		{
			stk.pop();
			target++;
			que.push('-');
		}
	}
	
	if(!stk.empty())
	{
		cout<<"NO";
	}
	else
	{
		while(!que.empty())
		{
			printf("%c\n",que.front());
			que.pop();
		}
	}
}