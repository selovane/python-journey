def is_increasing(n, numbers):
    numbers = set(numbers)
    return n == len(numbers)


t = int(input())
for _ in range(t):
    n = int(input())
    numbers = list(map(int, input().split()))
    if is_increasing(n, numbers):
        print('YES')

    else:
        print('NO')
