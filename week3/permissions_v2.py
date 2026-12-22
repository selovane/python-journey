def is_allowed(role, action):
    if action in ROLE_PERMISSIONS.get(role, set()):
        return True
    return  False

ROLE_PERMISSIONS = {
    'viewer': {'read'},
    'editor': {'read', 'write'},
    'admin': {'read', 'write', 'delete'}
}

role = input('Enter a role: ')
action = input('Enter an action: ')

result = 'Allowed' if is_allowed(role, action) else 'Denied'

print(result)
print('Permissions that admin has but not editor:',
      ROLE_PERMISSIONS['admin'] - ROLE_PERMISSIONS['editor'])