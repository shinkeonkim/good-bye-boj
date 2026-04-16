#include <iostream>
using namespace std;
unsigned long long int N;
void f(unsigned long long int n)
{
	if(n>0) f(n/2);
	if(n%2==0&&n!=0)
	{
		cout<<"0";
	}
	else if(n!=0)cout<<"1";
}
int main()
{
	cin>>N;
	f(N);
}