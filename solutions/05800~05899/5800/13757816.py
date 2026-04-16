for i in range(int(input())):
    L=list(map(int,input().split()));A=L[0];L=L[1:];Max=0;L.sort()
    for k in range(A-1): Max=max(Max,L[k+1]-L[k])
    print("Class {}\nMax {}, Min {}, Largest gap {}".format(i+1,L[A-1],L[0],Max))