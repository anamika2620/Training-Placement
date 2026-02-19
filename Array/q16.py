
# 16. Check if Two Arrays Are Equal: if two arrays contain the same elements
arr1 = [1,2,3]
arr2 = [3,2,1]
if sorted(arr1) == sorted(arr2):
    print("Arrays are equal")
else:
    print("Not equal")
