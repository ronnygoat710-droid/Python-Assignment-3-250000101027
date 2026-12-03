items = [1, 2, 2, 3, 1, 4]
unique = []
for value in items:
    if value not in unique:
        unique.append(value)
print(unique)
