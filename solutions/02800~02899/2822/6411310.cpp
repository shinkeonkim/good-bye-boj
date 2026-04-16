#include <iostream>
#include <algorithm>
using namespace std;
struct st
{
	int X,N;	
};
st ar[10],ans[6];
int compare(st a, st b)
{
	if(a.X>b.X) return true;
	else return false;
}
int compare2(st a,st b)
{
	if(a.N<b.N)return true;
	else return false;
}
int Sum=0;
int main()
{
	for(int x=1; x<=8; x++)
	{
		int a;
		scanf("%d",&a);
		ar[x].X=a;
		ar[x].N=x;
	}
	sort(ar+1,ar+9,compare);
	for(int x=1; x<=5; x++)
	{
		Sum+=ar[x].X;
	}
	sort(ar+1,ar+6,compare2);
	printf("%d\n",Sum);
	for(int x=1; x<=5; x++)
	{
		printf("%d ",ar[x].N);
	}
}