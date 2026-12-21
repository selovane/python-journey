
user = {"name": "Ali", "email": "ali@mail.com", "is_admin": False}
allowed_fields = {'name', 'email'}
request_data = {"email": "new@mail.com", "name": "Mehrob", "is_admin": True}

for key, value in request_data.items():
    if key in allowed_fields and key in user.keys():
        user[key] = value
    else:
        print('Ignored field:', key)

print(user)