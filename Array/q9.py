
# 9. Remove Duplicates from Array: Remove duplicates from the array while maintaining order.
arr = [4, 2, 5, 2, 3, 4, 1]
seen = set()
result = []

for num in arr:
    if num not in seen:
        seen.add(num)
        result.append(num)
print(result)
