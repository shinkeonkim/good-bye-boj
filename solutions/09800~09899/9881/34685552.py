n = int(input())
L = sorted([int(input()) for i in range(n)])
D = [0]*n

l = 0
r = n-1

for i in range(n):
  if L[i] == L[0]:
    l = i

for i in range(n-1, -1, -1):
  if L[i] == L[-1]:
    r = i


while l < r and L[r] - L[l] > 17:
  l_cost = 0
  r_cost = 0
  for i in range(l+1):
    l_cost += (D[i]+ 1)**2 - D[i]**2
  
  for i in range(n-1, r-1, -1):
    r_cost += (D[i]+1)**2 - D[i]**2

  if l_cost < r_cost:
    for i in range(l+1):
      D[i] += 1
      L[i] += 1
  else:
    for i in range(n-1, r-1, -1):
      D[i] += 1
      L[i] -= 1

  
  for i in range(n):
    if L[i] == L[0]:
      l = i
  
  for i in range(n-1, -1, -1):
    if L[i] == L[-1]:
      r = i

print(sum([i*i for i in D]))