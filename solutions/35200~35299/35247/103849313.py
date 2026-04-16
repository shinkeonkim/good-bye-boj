n=int(input())

i=1

while 2**i - 1 < n:
    i*=2

if i == 1:
    print("1 bit")
else:
    print(i, "bits")
    