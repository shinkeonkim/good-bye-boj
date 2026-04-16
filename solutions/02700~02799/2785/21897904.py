def solve(L):
    if(len(L) == 2):
        return 1
    ret = 0
    ret +=1
    L[0]-=1
    if(L[0] == 0):
        L.pop(0)
    L.pop(len(L)-1)
    L.pop(len(L)-1)

    while len(L) > 1:
        L[0]-=1
        ret +=1
        if L[0] == 0:
            L.pop(0)
        L.pop(len(L)-1)
    if len(L) == 1 and L[0] > 0:
        ret +=1
    return ret


n = int(input())
L = list(map(int,input().split()))
L.sort()
print(solve(L))
