n = int(input())
L = list(map(int,input().split()))
print('TAK' if 3 in [len(set([L[i],L[i+1],L[i+2]])) for i in range(0, n-2)] else 'NIE')
