#include <iostream>
#include <stack>
#include <stdio.h> 
#include <string.h>
using namespace std;
int n;
char cc='1',ar[1000];
int main()
{
	cin>>n;
	while(n>0)
	{
		scanf("%s",ar);
		stack <int> st;
		for(int x=0; x<strlen(ar); x++)
		{
			cc=ar[x];
			if(cc=='(') st.push(1);
			else
			{
				if(!st.empty())
				{
					st.pop();
				}
				else
				{
				goto A;
				}
			}
		}
		
		if(!st.empty()) 
		{
			A:
			printf("NO\n");
		}
		else 
		{
			printf("YES\n");
		}
		n--;
	}
	
}