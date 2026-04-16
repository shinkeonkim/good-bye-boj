#include <iostream>
#include <algorithm>
#include <string.h>
using namespace std;
int l,c,aCnt,bCnt;
char ar[30],ans[30];
int Check[30];
int f(int x,int y)
{
	ans[x]=ar[y];
	if(x==l)
	{
		aCnt=0,bCnt=0;
		
		for(int z=0; z<l; z++)
		{
			if(ans[z]=='a') aCnt++;
			else if(ans[z]=='e')aCnt++;
			else if(ans[z]=='i')aCnt++;
			else if(ans[z]=='o')aCnt++;
			else if(ans[z]=='u')aCnt++;
			else bCnt++;
		}
		
		if(aCnt<1) ;
		else if(bCnt<2);
		else if(strlen(ans)==l)
		{
			printf("%s\n",ans);
		}
	}
	else if(x<l)
	{
		
		for(int t=y+1; t<=c; t++)
		{
			if(Check[t]!=1)
			{
				Check[t]=1;
				f(x+1,t);
				Check[t]=0;
			}
		}
		
		
	}
}
int main()
{
	cin>>l>>c;
	for(int x=0; x<c; x++)cin>>ar[x];
	sort(ar,ar+c);
	for(int x=0; x<c; x++)
	{
		Check[x]=1;
		f(0,x);
		Check[x]=0;
	}
}