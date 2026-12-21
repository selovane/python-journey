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

print('Roles that admin has but not editor:',
      ROLE_PERMISSIONS.get('admin') - ROLE_PERMISSIONS.get('editor'))