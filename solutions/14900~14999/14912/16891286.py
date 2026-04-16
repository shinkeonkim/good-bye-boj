n,k = input().split()
s = 0
for i in range(1,int(n)+1):
    s += str(i).count(k)
print(s)