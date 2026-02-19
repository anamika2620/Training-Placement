
# 13. Find Duplicates in an Array
arr = [1,2,3,4,2,5,1]
seen = set()
duplicates = set()

for num in arr:
    if num in seen:
        duplicates.add(num)
    else:
        seen.add(num)
print(list(duplicates))
