L=list(map(int,input().split()))
print(sum([max(L)-i for i in L]))