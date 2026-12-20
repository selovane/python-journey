n = int(input('Enter starting number: '))
for i in range(n, n + 10):
    for j in range(1, 11):
        print(f'{i * j:>4}', end=' ')

    print()
