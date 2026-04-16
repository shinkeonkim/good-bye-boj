"""
[16923: 다음 다양한 단어](https://www.acmicpc.net/problem/16923)

Tier: Silver 1
Category: implementation, string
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

def next_permutation(arr):
  n = len(arr)
  i = n - 1

  while i > 0 and arr[i - 1] >= arr[i]:
    i -= 1
  
  if i == 0:
    return False, []

  j = n - 1
  
  while arr[i - 1] >= arr[j]:
    j -= 1
  
  arr[i - 1], arr[j] = arr[j], arr[i - 1]
  
  k = n - 1
  
  while i < k:
    arr[i], arr[k] = arr[k], arr[i]
    i += 1
    k -= 1
  
  return True, arr


def next_permutation_refactor(arr):
  n = len(arr)
  i = n - 1

  while i > 0 and arr[i - 1] >= arr[i]:
    i -= 1
  
  if i == 0:
    return False, []

  j = n - 1
  
  while arr[i - 1] >= arr[j]:
    j -= 1
  
  arr[i - 1], arr[j] = arr[j], arr[i - 1]
  
  k = n - 1
  
  arr = arr[:i]
  
  return True, arr

def solve():
  s = input()
  
  if len(s) < 26:
    for i in range(26):
      c = chr(i + 97)
      
      if c in s:
        continue
      
      print(s + c)
      return

  is_possible, s = next_permutation_refactor([*map(ord, s)])
  
  if is_possible:
    print("".join([*map(chr, s)]))
  else:
    print(-1)



if __name__ == "__main__":
  tc = 1
  for t in range(1, tc+1):
    ret = solve()
