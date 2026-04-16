#include <iostream>
#include <stack>
#include <stdio.h>
using namespace std;
int main()
{
	int n,a;
	char ar[10];
	stack <int> st; 
	cin>>n;
	for(int x=0; x<n; x++)
	{
		for(int y=0; y<10; y++) ar[y]='0';
		scanf("%s",ar);
		if(ar[0]=='p')
		{
			if(ar[1]=='o')//pop
			{
				if(st.empty()) cout<<"-1\n";
				else 
				{
					printf("%d\n",st.top());
					st.pop();
				}
			}
			else if(ar[1]=='u')
			{
				scanf("%d\n",&a);
				st.push(a);
			}
		}
		else if(ar[0]=='t') //top
		{
			if(st.empty()) cout<<"-1\n";
			else printf("%d\n",st.top());
		}
		else if(ar[0]=='e') //empty
		{
			if(st.empty()) cout<<"1\n";
			else cout<<"0\n";
		}
		else if(ar[0]=='s') //size
		{
			printf("%d\n",st.size());
		}
	}
}