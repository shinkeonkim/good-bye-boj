"""
[35409: 제4회 디미고 프로그래밍 챌린지](https://www.acmicpc.net/problem/35409)

Tier: Bronze 4
Category: implementation, case_work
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
  l = [
    [6, 30, 9, 0],
    [9, 50, 10, 0],
    [10, 50, 11, 0],
    [11, 50, 12, 0],
    [12, 50, 13, 50],
    [14, 40, 14, 50],
    [15, 40, 15, 50],
    [16, 40, 22, 50]
  ]
  
  h, m = mii()
  
  for h1, m1, h2, m2 in l:
    if h1 * 60 + m1 <= h * 60 + m <= h2 * 60 + m2:
      return "Yes"
  
  return "No"


if __name__ == "__main__":
  tc = 1
  for t in range(1, tc+1):
    p(solve())
