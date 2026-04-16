"""
[13239: Combinations](https://www.acmicpc.net/problem/13239)

Tier: Silver 1
Category: math, dp, combinatorics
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

ncr_dp = [[-1]*1100 for _ in range(1100)]
MOD = 1000000007

def ncr(n, r):
  if ncr_dp[n][r] != -1:
    return ncr_dp[n][r]
  
  if r == 0 or n == r:
    ncr_dp[n][r] = 1
    return ncr_dp[n][r]

  if r == 1:
    ncr_dp[n][r] = n
    return ncr_dp[n][r]
  
  ncr_dp[n][r] = (ncr(n-1, r-1) + ncr(n-1, r)) % MOD
  return ncr_dp[n][r]


def solve():
  a, b = mii()
  print(ncr(a, b))


if __name__ == "__main__":
  tc = ii()
  for t in range(1, tc+1):
    ret = solve()
