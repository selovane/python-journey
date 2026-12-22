from math import  sqrt

def is_prime(n):
    """Return True if n is prime number."""
    for i in range(2, int(sqrt(n)) + 1):
        if n % i == 0:
            return False
    return True

while True:
    n = int(input('Enter a number: '))
    if n < 1:
        print('Enter a positive number!')

    else:
        break

if n != 1 and is_prime(n):
    print(f'{n} is prime')

else:
    print(f'{n} is not prime')
