ROLE_PERMISSIONS = {
    'viewer': {'read'},
    'editor': {'read', 'write'},
    'admin': {'read', 'write', 'delete'}
}

role = input('Enter a role: ')
action = input('Enter an action: ')

if action in ROLE_PERMISSIONS.get(role, set()):
    print('Allowed')

else:
    print('Denied')

print('Permissions that admin has but not editor:',
      ROLE_PERMISSIONS['admin'] - ROLE_PERMISSIONS['editor'])