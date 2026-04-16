#include <iostream>
#include <string>
#include <algorithm>
using namespace std;
int N;
string ar[330],k;
int main()
{
	cin>>N;
	for(int x=1; x<=N; x++) cin>>ar[x];
	for(int x=1; x<=N; x++)
	{
		k=ar[x];
		transform(k.begin(),k.end(),k.begin(),::toupper);
		switch(k[k.length()-1])
		{
			case 'A':
			case 'E':
			case 'I':
			case 'O':
			case 'U':
				cout<<"Case #"<<x<<": "<<ar[x]<<" is ruled by a queen.\n";
				break;
			case 'Y':
				cout<<"Case #"<<x<<": "<<ar[x]<<" is ruled by nobody.\n";
				break;
			default:
				cout<<"Case #"<<x<<": "<<ar[x]<<" is ruled by a king.\n";
				break;
		}
	}
}