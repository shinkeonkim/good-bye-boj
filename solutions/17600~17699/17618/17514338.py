s = 0
for i in range(1,int(input())+1):
    c = sum(list(map(int,list(str(i)))))
    if i % c ==0:
        s+=1
print(s)