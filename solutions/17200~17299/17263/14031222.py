a=input()
L=[]
while True:
    try:
        b=list(map(int,input().split()))
    except:
        break
    b.extend(L)
b.sort()
print(b[-1])