
items = input('Enter items: ')
items = items.split()
unique_items = set()

i = 0
while i < len(items):
    item = items[i]
    if item in unique_items:
        items.pop(i)

    else:
        unique_items.add(item)
        i += 1

print(items)
