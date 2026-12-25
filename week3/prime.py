from math import sqrt
def positive_number(n):
    "Returns n only when it's positive"
    while True:
        if n < 1:
            print('Enter number bigger than 0!')
        else:
            return n
        n = int(input('Enter a positive number: '))

def is_prime(n):
    """Return True if n is prime number."""
    if n <= 1:
        return False
    for i in range(2, int(sqrt(n)) + 1):
        if n % i == 0:
            return False
    return True

n = int(input('Enter a positive number: '))
n = positive_number(n)

if is_prime(n):
    print(f'{n} is prime')

else:
    print(f'{n} is not prime')
