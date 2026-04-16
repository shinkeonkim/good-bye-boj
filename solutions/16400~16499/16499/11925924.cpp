#include <iostream>
#include <string>
#include <algorithm>
using namespace std;
string ar[110];
string A[110];
int N,Cnt=1;
int main()
{
	cin>>N;
	for(int x=0; x<N; x++) cin>>ar[x];
	for(int x=0; x<N; x++)
	{
		for(int y='a'; y<='z'; y++) A[x].push_back('0');
		
		for(int y=0; y<ar[x].length(); y++)
		{
			A[x][ar[x][y]-'a']++;	
		}
	}	
	sort(A,A+N);
	for(int x=1; x<N; x++)
	{
		if(A[x].compare(A[x-1])!=0) Cnt++;
	}
	cout<<Cnt;
} 