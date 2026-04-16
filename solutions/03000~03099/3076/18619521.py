R,C=list(map(int,input().split()))
A,B=list(map(int,input().split()))
k = ['X','.']
d = 0
for y1 in range(R):
    for y2 in range(A):
        for x1 in range(C):
            for x2 in range(B):
                print(k[d%2],end="")
            d+=1
        d-=C
        print()
    d+=1