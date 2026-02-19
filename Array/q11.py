
# 11. Remove given Element from Array
arr = [1,2,3,4,2,5]
x = 2
result = []

for num in arr:
    if num != x:
        result.append(num)
print(result)
