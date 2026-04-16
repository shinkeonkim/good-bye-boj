f=lambda a:int(a) if a>=0 else int(a)-1
n=int(input())
l=[[*map(float,input().split())] for _ in range(n)]
print(2*n/sum(1 for i in l if f(i[0])!=f(i[2])))