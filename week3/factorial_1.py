def factorial(n):
    """Returns factorial of n"""
    if n <= 1:
        return 1

    return n * factorial(n - 1)

while True:
    n = int(input('Enter a positive number: '))
    if n < 0:
        print('Enter a number greater or equal to 0!')

    else:
        break

result = factorial(n)
print(result)