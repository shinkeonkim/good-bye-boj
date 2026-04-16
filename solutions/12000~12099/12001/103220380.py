"""
[12001: Load Balancing (Bronze)](https://www.acmicpc.net/problem/12001)

Tier: Silver 4
Category: bruteforcing
"""


import sys
from math import sqrt, pi, sin, factorial, ceil, floor
from datetime import datetime, timedelta
from collections import deque, defaultdict, Counter
from itertools import permutations, combinations, product
from bisect import bisect_left, bisect_right
from heapq import heappush, heappop, heapify
from functools import reduce, lru_cache
from operator import itemgetter, attrgetter, mul, add, sub, truediv
from typing import List, Tuple, Dict, Set, Any, Union
from fractions import Fraction

SYS_INPUT = True
RECURSION_LIMIT = 10 ** 7
SET_RECURSION = False
BLANK = " "

if SET_RECURSION:
  sys.setrecursionlimit(RECURSION_LIMIT)

inp = lambda : sys.stdin.readline().rstrip() if SYS_INPUT else input()
mii = lambda : [*map(int,inp().split())]
mfi = lambda : [*map(float,inp().split())]
ii = lambda : int(inp())
fi = lambda : float(inp())
isplit = lambda : inp().split()
p = print

def gcd(a, b): return gcd(b, a % b) if b > 0 else a
def lcm(a, b): return a * b // gcd(a, b)
def near_integer(x): return int(x + 0.5) if x >= 0 else int(x - 0.5)
def round_up_half(n): return floor(n + 0.5)
def rotate90(l): return [''.join(x) for x in zip(*l[::-1])]
def transpose(matrix): return list(map(list, zip(*matrix)))
def arithmetic_seq_sum(a, n, d): return (a * n + n * (n - 1) * d  // 2)

def get_max_cnt(l, x, y):
  cnt = [0, 0, 0, 0]
  
  for i in l:
    if i[0] == x:
      return 1e30
    if i[1] == y:
      return 1e30
    
    if i[0] < x and i[1] < y:
      cnt[0] += 1
    elif i[0] < x and i[1] > y:
      cnt[1] += 1
    elif i[0] > x and i[1] < y:
      cnt[2] += 1
    elif i[0] > x and i[1] > y:
      cnt[3] += 1
  
  # print(x, y, cnt)
  return max(cnt)
    

def solve():
  n, B = mii()
  l = [mii() for _ in range(n)]
  
  x = sorted(set([i[0] for i in l]))
  y = sorted(set([i[1] for i in l]))
  ans = 1e30
  
  for xx in x:
    for yy in y:
      for x_offset in range(-2, 3):
        for y_offset in range(-2, 3):
          ans = min(ans, get_max_cnt(l, xx + x_offset, yy + y_offset))

  print(ans)

if __name__ == "__main__":
  tc = 1
  for t in range(1, tc+1):
    ret = solve()
