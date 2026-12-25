def is_reversed(a, b):
    return a == b[::-1]


a = input()
b = input()
if is_reversed(a, b):
    print('YES')

else:
    print('NO')
