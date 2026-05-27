# Remove Duplicates from List Without Built-in Functions

n = int(input("Enter number of elements: "))

arr = []

for i in range(n):
    value = int(input())
    arr.append(value)

result = []

for item in arr:
    found = False

    for x in result:
        if x == item:
            found = True
            break

    if not found:
        result.append(item)

print("List after removing duplicates:")
print(result)