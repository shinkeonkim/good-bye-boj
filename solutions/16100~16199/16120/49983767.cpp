#include <iostream>
#include <string>
#include <vector>

using namespace std;

string a;
vector <char> V;

int main() {
	cin >> a;
	for(int x = 0; x < a.length(); x++) {
		V.push_back(a[x]);
		while(V.size() > 3) {
			if(V[V.size()-4]=='P'&&V[V.size()-3]=='P'&&V[V.size()-2]=='A'&&V[V.size()-1]=='P') {
				V.erase(V.end()-4,V.end());
				V.push_back('P');
			}
			else break;
		}
	}
	if(V.size() == 1 && V[0] =='P') cout<<"PPAP";
	else cout << "NP";
}