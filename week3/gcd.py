def gcd(a, b):
    """Returns gcd of a and b"""
    if b == 0:
        return a

    return gcd(b, a % b)

result = gcd(9, 12)
print(result)