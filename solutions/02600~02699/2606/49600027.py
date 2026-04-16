"""
[2606: 바이러스](https://www.acmicpc.net/problem/2606)

Tier: Bronze
Category: 그래프 이론, 그래프 탐색, 너비 우선 탐색, 깊이 우선 탐색
"""

"""
# Tip! 인접행렬 표기 방법

## 가중치가 없는 그래프

- 0: 간선이 없다.
- 1: 간선이 있다.

## 가중치가 있는 그래프

- 0: 간산이 없다.
- 그 외의 양/음수: 간선이 있고, 가중치가 해당하는 수만큼 있다.
"""

def dfs(v, node, arr, chk_arr):
  chk_arr[node] = 1

  for idx in range(v):
    if arr[node][idx] and not chk_arr[idx]:
      dfs(v, idx, arr, chk_arr)


v = int(input()) # v는 vertex의 약어로 자주 사용하는 변수명입니다.
e = int(input()) # e는 edge의 약어로 자주 사용하는 변수명입니다.

arr = [[0] * v for _ in range(v)] # 인접 행렬
chk_arr = [0] * v # i번째 정점(노드)에 방문을 했는지를 저장하는 배열

for _ in range(e):
  a, b = map(int,input().split())
  a -= 1
  b -= 1
  # 편의를 위해 문제 상의 i번째 정점을 i - 1번째 인덱스에 저장함.

  arr[a][b] = 1 # a -> b 간선을 표기함.
  arr[b][a] = 1 # b -> a 간선을 표기함.

dfs(v, 0, arr, chk_arr)

print(sum(chk_arr) - 1)
