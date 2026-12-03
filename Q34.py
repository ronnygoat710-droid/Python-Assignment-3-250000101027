items = [10, 20, 30, 40]
index = int(input("Enter index to remove: "))
if 0 <= index < len(items):
    removed = items.pop(index)
    print("Removed:", removed)
print(items)
