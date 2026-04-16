L = []

for i in range(int(input())):
  w,h = map(int, input().split())
  L.append([w*w+h*h, i])

L.sort(key = lambda t : (-t[0], t[1]))

for i in L:
  print(i[1] + 1)
