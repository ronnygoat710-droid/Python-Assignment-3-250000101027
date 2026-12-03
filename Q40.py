a = [1, 2, 3, 4]
b = [3, 4, 5, 6]
common = []
for value in a:
    if value in b and value not in common:
        common.append(value)
print(common)
