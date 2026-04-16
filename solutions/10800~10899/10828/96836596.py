import sys
inp = lambda : sys.stdin.readline().rstrip()

stack = []
n = int(inp())

for i in range(0, n, 1):
  order = inp()
  if 'push' == order[:4]:
    order, num = map(str, order.split())
    stack.append(int(num))
    # print(*stack)
  elif order == 'pop':
    if len(stack) == 0:
      print(-1)
    else:
      print(stack[-1])
      stack.pop()
  elif order == 'size':
    print(len(stack))
  elif order == 'top':
    if len(stack) == 0:
      print(-1)
    else:
      print(stack[-1])
  elif order == 'empty':
    if len(stack) == 0:
      print(1)
    else:
      print(0)