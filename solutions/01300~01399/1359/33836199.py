from itertools import combinations

n, m, k = map(int,input().split())

option = [i for i in range(n)]
ans = [i for i in range(m)]
all = [*combinations(option, m)]

top = 0

for i in all:
  cnt = 0
  for j in range(m):
    if i[j] in ans:
      cnt+=1
  if cnt >= k:
    top += 1

print(top / len(all))