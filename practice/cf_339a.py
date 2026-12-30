def sort_123(s):
    s = sorted(s)
    ind = len(s) // 2
    s = "+".join(s[ind:])
    return s


s = input()
print(sort_123(s))
