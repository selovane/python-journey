def factorial(n):
    """Returns factorial of n"""
    result = 1
    for i in range(2, n + 1):
        result *= i

    return  result

while True:
    n = int(input('Enter a positive number: '))
    if n < 1:
        print('Enter a number greater than 0!')

    else:
        break

result = factorial(n)
print(result)