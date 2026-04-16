A=B=0
for i in range(0,int(input())):
    a,b=map(int,input().split())
    if(a>b): A+=1
    if(a<b): B+=1
print(A,B)