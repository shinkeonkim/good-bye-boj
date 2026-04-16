n = int(input())
L = [*map(int,input().split())]
d = {}
d2 = {}
ans = 0

for i in L:
  try:
    d[i] += 1
    d2[i] += 1
  except:
    d[i] = 1
    d2[i] = 1

for i in range(n):
  for j in range(i+1, n):
    try:
      if L[i] + L[j] == L[i] and d2[L[i]] == 1:
        continue

      if L[i] + L[j] == L[j] and d2[L[j]] == 1:
        continue
      
      if L[i] + L[j] == L[i] == L[j] and d2[L[i]] == 2:
        continue

      ans += d[L[i] + L[j]]
      d[L[i] + L[j]] = 0
    except:
      continue

print(ans)
