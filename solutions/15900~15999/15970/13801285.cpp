#include <iostream>
#include <algorithm>
using namespace std;
int N,S;
int i,j,a[1100],b[1100],a_cnt,b_cnt;
int main()
{
    cin>>N;
    for(int x=0; x<N; x++)
    {
        cin>>i>>j;
        if(j==1) a[a_cnt++]=i;
        else b[b_cnt++]=i;
    }

    sort(a,a+a_cnt);
    sort(b,b+b_cnt);


    S+=a[1]-a[0]+b[1]-b[0];
    S+=a[a_cnt-1]-a[a_cnt-2];
    S+=b[b_cnt-1]-b[b_cnt-2];

    for(int x=1; x<a_cnt-1; x++)
    {
        S+=min(a[x]-a[x-1],a[x+1]-a[x]);
    }
    for(int x=1; x<b_cnt-1; x++)
    {
        S+=min(b[x]-b[x-1],b[x+1]-b[x]);
    }
    cout<<S;
}