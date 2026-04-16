"""
[13923: 오버워치 월드컵](https://www.acmicpc.net/problem/13923)

Tier: Silver 3
Category: implementation, string, bruteforcing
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

def to_set_key(l):
  return tuple(sorted(list(set(list(l)))))

def solve(n):
  l = [inp() for _ in range(n)]
  
  c = Counter(l)
  
  for i in l:
    row = to_set_key(i)
    
    c[row] += 1
  
  standard_set = ()
  mx = max(c.values())
  for k, v in c.items():
    if v == mx:
      standard_set = k
      break
  
  ans_axis = [-1, -1]
  as_is = None

  for y in range(n):
    i = l[y]
    row = to_set_key(i)
    
    if row != standard_set:
      ans_axis[0] = y + 1
      as_is = (set(standard_set) - set(row)).pop()
      
      break
  
  for x in range(n):
    col = []
    for y in range(n):
      col.append(l[y][x])
    
    col = to_set_key(col)
    
    if col != standard_set:
      ans_axis[1] = x + 1
      break
    
  print(*ans_axis, as_is)

if __name__ == "__main__":
  while 1:
    try:
      n = ii()
    except:
      break
    solve(n)