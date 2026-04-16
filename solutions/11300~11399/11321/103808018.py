"""
[11321: Addition Affliction](https://www.acmicpc.net/problem/11321)

Tier: Silver 5
Category: implementation, string, bruteforcing, parsing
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

def solve(s):
  l = map(int, s.split("+"))
  d = defaultdict(list)
  for i in l:
    d[i % 10].append(i)
  
  ans = []
  ans.extend(d[0])
  
  left = []
  for i in range(1, 5):
    a = len(d[i])
    b = len(d[10 - i])
    mn = min(a, b)
    
    for j in range(mn):
      ans.append(d[i][j])
      ans.append(d[10-i][j])
      
    left.extend(d[i][mn:])
    left.extend(d[10-i][mn:])
  
  ans.extend(d[5])
  ans.extend(left)
  print(*ans, sep="+")


if __name__ == "__main__":
  while 1:
    s = inp()
    
    if s == '0':
      break
    
    solve(s)