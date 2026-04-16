import sys
from math import sqrt, pi, sin, cos, factorial, ceil, floor
from datetime import datetime, timedelta
# sys.setrecursionlimit(10**7)

BLANK = " "

# inp = input
inp = lambda : sys.stdin.readline().rstrip()
mii = lambda x = BLANK : [*map(int,inp().split(x))]
mfi = lambda x = BLANK : [*map(float,inp().split(x))]
ii = lambda : int(inp())
fi = lambda : float(inp())
prt = print
def gcd(a, b): return gcd(b, a % b) if b > 0 else a
def lcm(a, b): return a * b // gcd(a, b)


def solve():
  title, time = inp().split(",")

  time = int(time)

  # 1min: 60
  # 1hour: 60 * 60
  # 1day: 60 * 60 * 24
  # 1 year: 365 * 60 * 60 * 24

  MIN = 1
  HOUR = MIN * 60
  DAY = HOUR * 24
  YEAR = DAY * 365

  ret = []

  if time >= YEAR:
    ret.append(f"{time // YEAR} year(s)")
    time %= YEAR
  
  if time >= DAY:
    ret.append(f"{time // DAY} day(s)")
    time %= DAY
  
  if time >= HOUR:
    ret.append(f"{time // HOUR} hour(s)")
    time %= HOUR
  
  if time >= MIN:
    ret.append(f"{time // MIN} minute(s)")
    time %= MIN
  
  prt(f"{title} -", *ret)


if __name__ == "__main__":
  tc = ii()

  for t in range(1, tc+1):
    ret = solve()