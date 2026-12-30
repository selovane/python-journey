def winner(a: str) -> str:
    if a.count('A') > a.count('D'):
        return 'Anton'

    elif a.count('A') < a.count('D'):
        return 'Danik'

    return 'Friendship'


n = int(input())
a = input()
print(winner(a))
