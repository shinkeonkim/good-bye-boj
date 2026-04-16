import sys
from math import sqrt, pi, sin, factorial
inp = lambda : sys.stdin.readline()[:-1].strip()
mii = lambda x = " " : [*map(int,inp().split(x))]
mfi = lambda x = " " : [*map(float,inp().split(x))]
ii = lambda : int(inp())
fi = lambda : float(inp())
p = print


def solve():
  N, Q = mii()
  
  d = {}

  for _ in range(Q):
    k = ii() - 1
  
    # 대문자 1, 소문자 0
    default = 1 if k % 10 in [0, 3, 6] else 0
    
    val = d.get(k, default)
    
    d[k] = 1 - val

    ans = 3 * (N // 10)
    ans += 0 if N % 10 < 3 else (1 if N % 10 < 6 else 2)

    for k, v in d.items():
      if k % 10 in [0, 3, 6]:
        if v == 0:
          ans -= 1
      else:
        if v == 1:
          ans += 1
    p(ans)
  
if __name__ == "__main__":
  tc = 1

  for t in range(1, tc+1):
    ret = solve()
