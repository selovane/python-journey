items = input('Enter items: ')
items = items.split()
uq_items = []
unique_items = set()

for item in items:
    if item in unique_items:
        continue

    unique_items.add(item)
    uq_items.append(item)

print("".join(uq_items))

