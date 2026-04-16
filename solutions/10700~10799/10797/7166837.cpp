#include <iostream>
using namespace std;
int N,A,C;
int main()
{
	cin>>N;
	for(int x=0; x<5; x++)
	{
		cin>>A;
		if(A==N)C++;
	}cout<<C;
} 