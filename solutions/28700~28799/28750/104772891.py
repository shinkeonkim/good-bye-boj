"""
[28750: Похожие заказы](https://www.acmicpc.net/problem/28750)

Tier: Silver 1
Category: string, bruteforcing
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

def get_diff_c(c, d: int):
  diff = ord(c) - ord('a') - d
  if diff < 0:
    diff += 26
  return diff

def get_new(l, diff: int):
  return [get_diff_c(i, diff) for i in l]

def kmp(text, pattern):
  # KMP 알고리즘을 사용하여 text에서 pattern이 있는지 확인
  n, m = len(text), len(pattern)
  
  # LPS 배열 계산
  lps = [0] * m
  j = 0
  for i in range(1, m):
    while j > 0 and pattern[i] != pattern[j]:
      j = lps[j - 1]
    if pattern[i] == pattern[j]:
      j += 1
      lps[i] = j
  
  # 텍스트에서 패턴 검색
  j = 0
  for i in range(n):
    while j > 0 and text[i] != pattern[j]:
      j = lps[j - 1]
    if text[i] == pattern[j]:
      j += 1
    if j == m:
      return True, i - m + 1
  
  return False, -1
  

def solve():
  n = ii()
  a = inp()
  b = inp()
  
  for diff in range(-25, 26):  
    _a = get_new(a, 0)
    _b = get_new(b, diff)
  
    a_2 = _a + _a
    
    is_possible, idx = kmp(a_2, _b)

    if idx != 0:
      idx = n - idx
    
    if is_possible:
      print("Success")
      print(idx, diff)
      return

  print("Impossible")

if __name__ == "__main__":
  tc = 1
  for t in range(1, tc+1):
    ret = solve()
