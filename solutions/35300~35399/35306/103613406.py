n,q = map(int, input().split())
l = [[*map(int, input().split())] for _ in range(n)]  
print(sum(int(any(all(l[i][j] > l[k][j] for k in range(n) if k != i) for j in range(q))) for i in range(n)))