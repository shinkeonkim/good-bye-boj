a, b = map(int, input().split())

org_b = (100 * (100 - a) / (100 - b)) * b / 100
c =  a / org_b
print(f"{c:.8f}")

# 60 30

# 60퍼 40퍼
# 60t, 40t

# 30%, 70% (100 - b)
# x   40t

# S * 70 / 100 = (100 - a)
# S = 100 * b / d

