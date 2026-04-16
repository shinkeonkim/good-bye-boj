"""
[6296: Crazy Search](https://www.acmicpc.net/problem/6296)

Tier: Silver 5
Category: data_structures, string, set, hash_set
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

def solve():
  n, m = mii()
  cnt = Counter()
  
  s = input()
  
  st = set()
  
  category_count = 0
  for i in range(min(n - 1, len(s))):
    cnt[s[i]] += 1
    if cnt[s[i]] == 1:
      category_count += 1
  
  for i in range(n - 1, len(s)):
    cnt[s[i]] += 1
    
    if cnt[s[i]] == 1:
      category_count += 1
    
    if category_count <= m:
      st.add(s[i-n+1:i+1])
    
    cnt[s[i - (n - 1)]] -= 1
    if cnt[s[i - (n - 1)]] == 0:
      category_count -= 1
  
  print(len(st))


if __name__ == "__main__":
  tc = 1
  for t in range(1, tc+1):
    ret = solve()
