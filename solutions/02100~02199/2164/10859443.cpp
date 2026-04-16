#include <iostream>
#include <deque>
using namespace std;

deque <int> Q;
int N;
int main()
{
    cin>>N;
    for(int x=N; x>=1; x--) Q.push_back(x);

    for(int x=1; x<N; x++)
    {
        Q.pop_back();
        Q.push_front(Q.back());
        Q.pop_back();
    }
    cout<<Q.front();
}