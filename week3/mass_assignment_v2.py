def safe_update(user, data, allowed_fields):
    ignored_fields = []
    for key, value in data.items():
        if key in allowed_fields and key in user.keys():
            user[key] = value
        else:
            ignored_fields.append(key)

    return  ignored_fields

user = {"name": "Ali", "email": "ali@mail.com", "is_admin": False}
allowed_fields = {'name', 'email'}
request_data = {"email": "new@mail.com", "name": "Mehrob", "is_admin": True}

ignored_fields = safe_update(user, request_data, allowed_fields)
for field in ignored_fields:
    print('Ignored field:', field)

print(user)
