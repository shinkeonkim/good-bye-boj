# https://www.acmicpc.net/problem/21983
# 21983: Basalt Breakdown
# 구현
# Bronze 3

from math import sqrt

s = int(input()) # 육각형의 넓이
side = sqrt(2 * s / sqrt(27)) # 한변의 길이

print(side * 6)
