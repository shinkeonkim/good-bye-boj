#include <iostream>
#include <queue>
#include <vector>

using namespace std;
struct st{
	int Node,Cost;
};

bool operator <(st A, st B)
{
	return A.Cost>B.Cost;	
}

int Vertex,E,A,B,C,check[11000],Cnt,S;
st Z,Q;
vector <vector <st> > V(11000);
priority_queue <st> que;


int main()
{
	cin>>Vertex>>E;
	for(int x=0; x<E; x++)
	{
		cin>>A>>B>>C;
		Z.Node=B;
		Z.Cost=C;
		V[A].push_back(Z);
		Z.Node=A;
		V[B].push_back(Z);
	}
	Z.Cost=0;
	Z.Node=1;
	que.push(Z);
	while(!que.empty())
	{
		int X=que.top().Node;
		int Y=que.top().Cost;
		if(check[X]==1)
		{
			que.pop();
			continue;
		}
		//cout<<X<<" "<<Y<<endl;
		check[X]=1;
		S+=Y;
		que.pop();
		for(int i=0; i<V[X].size(); i++)
		{
			if(check[V[X][i].Node]!=1)
			{
				Q.Cost = V[X][i].Cost;
				Q.Node = V[X][i].Node;
				que.push(Q);
			}
		}
	}
	cout<<S;
	
}
