def compare_str(a: str, b: str) -> int:
    a = a.lower()
    b = b.lower()
    if a > b:
        return 1
    if a < b:
        return -1
    return 0


a = input()
b = input()
print(compare_str(a, b))
