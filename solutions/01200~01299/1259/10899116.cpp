#include <iostream>
using namespace std;
int A,C,ar[11];
int main()
{
	while(1)
	{
		cin>>A;
		if(A==0) return 0;
		C=0;
		while(A>0)
		{
			ar[C]=A%10;
			A/=10;
			C++;
		}
		int K=0;
		for(int x=0; x<C; x++)
		{
			if(ar[x]!=ar[C-x-1])
			{
				K=1;
				cout<<"no\n";
				break;
			}
		}
		if(K!=1) cout<<"yes\n";
	}
}