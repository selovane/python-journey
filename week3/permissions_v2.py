ROLE_PERMISSIONS = {
    'viewer': {'read'},
    'editor': {'read', 'write'},
    'admin': {'read', 'write', 'delete'}
}

def is_allowed(role, action):
    return action in ROLE_PERMISSIONS.get(role, set())

role = input('Enter a role: ')
action = input('Enter an action: ')

result = 'Allowed' if is_allowed(role, action) else 'Denied'

print(result)
print('Permissions that admin has but not editor:',
      ROLE_PERMISSIONS['admin'] - ROLE_PERMISSIONS['editor'])
