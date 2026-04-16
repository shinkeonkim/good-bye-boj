key = int(input())
s = input()

for i in s:
  if 'a' <= i <= 'z':
    print(end=chr((ord(i) - 97 - key + 26) % 26 + 97))
    key += 1
    if key == 26:
      key = 1
  else:
    print(end=i)

