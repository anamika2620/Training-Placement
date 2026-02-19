
# 14. Find Intersection of Two Arrays: Find the common elements between two arrays.
arr1 = [1,2,3,4,5]
arr2 = [3,4,5,6,7]

set1 = set(arr1)
intersection = []

for num in arr2:
    if num in set1:
        intersection.append(num)
print(intersection)
