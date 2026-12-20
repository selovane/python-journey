while True:
    number = int(input('Enter a positive number: '))
    if number > 0:
        break

total = 0
while number > 0:
    total += number % 10
    number //= 10

print(total)
