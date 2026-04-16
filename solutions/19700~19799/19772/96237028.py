# TODO
"""
[19772: Звезды на погонах](https://www.acmicpc.net/problem/19772)

Tier: Bronze 2 
Category: math, arithmetic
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


def solve():
  a, b, c, d, e = mii()
  # a : 최소 별
  # b : 최대 별
  # 원래 C개의 별
  # 제거할 최소 D
  # 제거할 최대 E

  # 10, 11, 12, 13, 14, 15, 16, 17, 18
  #  A구간    O   B 구간    O   C 구간

  # 2 3 4 5 6 7 8 9 10
  # O   O 

  minY = c - e
  maxY = c - d

  range_1 = set([*range(a, min(b + 1, c))])
  range_2 = set([*range(minY, maxY + 1)])

  all = set([*range(a, b + 1)]) - {minY, maxY}

  print(len(range_1 - range_2), len(all))


if __name__ == "__main__":
  tc = 1
  for t in range(1, tc+1):
    ret = solve()
