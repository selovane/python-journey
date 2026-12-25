users = [
    {"name": "Ali", "age": 21},
    {"name": "Sara", "age": 19},
    {"name": "Omar", "age": 25}
]

oldest = max(users, key=lambda u: u['age'])
by_name = sorted(users, key=lambda u: u['name'])

print("Oldest user:", oldest)
print("Sorted by name:", by_name)
