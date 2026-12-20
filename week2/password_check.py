
for _ in range(3):
    password = input('Create a password: ')
    if len(password) < 8:
        print('Password must have at least 8 characters!')

    found_digit = False
    found_capital = False
    for ch in password:
        if ch.isdigit():
            found_digit = True
        elif ch.isupper():
            found_capital = True

    if found_capital and found_digit and len(password) > 7:
        print('Password accepted.')
        break

    if not found_digit:
        print('Password must have at least 1 digit!')

    if not found_capital:
        print('Password must have at least 1 capital letter!')

else:
    print('Too many attempts. Try later.')

