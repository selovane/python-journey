
from math import sqrt

def is_prime(n):
    """Return True if n is prime number."""
    if n <= 1:
        return False
    for i in range(2, int(sqrt(n)) + 1):
        if n % i == 0:
            return False
    return True

n = int(input('Enter a positive number: '))

if is_prime(n):
    print(f'{n} is prime')

else:
    print(f'{n} is not prime')

test = [0, 1, 2, 3, 4, 17, 25, -7]
for t in test:
    print(f'{t}: {is_prime(t)}')
