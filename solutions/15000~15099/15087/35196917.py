def get_r(s):
    return sum([ord(i) - 65 for i in s])


def rotate_chr(s, n):
    return chr((ord(s) - 65 + n) % 26 + 65)


def rotate(s, n):
    ret = ""
    for i in s:
        ret += rotate_chr(i, n)
    return ret


def merge(a, b):
    ret = ""
    for i in range(len(a)):
        ret += rotate_chr(a[i], ord(b[i]) - 65)

    return ret


s = input()
s1 = s[: len(s) // 2]
s2 = s[len(s) // 2 :]

s1_r = get_r(s1)
s2_r = get_r(s2)

print(merge(rotate(s1, s1_r), rotate(s2, s2_r)))
