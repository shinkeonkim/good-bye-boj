"""
[12519: Music Collection (Small1)](https://www.acmicpc.net/problem/12519)

Tier: Silver 2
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

def solve():
  n = ii()
  
  songs = [input().upper() for _ in range(n)]
  count = Counter()
  
  for song in songs:
    st = set()
    for i in range(len(song)):
      for j in range(i + 1, len(song) + 1):
        st.add(song[i:j])
  
    for s in st:
      count[s] += 1
  
  if n == 1:
    print('""')
    return
  
  for song in songs:
    ar = []
    for i in range(len(song)):
      for j in range(i + 1, len(song) + 1):
        if count[song[i:j]] == 1:
          ar.append(song[i:j])
    ar = sorted(ar, key=lambda x: (len(x), x))
    
    if len(ar) == 0:
      print(":(")
    else:
      ans = ar[0]
      print(f'"{ar[0]}"')


if __name__ == "__main__":
  tc = ii()
  for t in range(1, tc+1):
    print(f"Case #{t}: ", end="\n")
    ret = solve()
