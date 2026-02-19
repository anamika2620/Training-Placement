
# 18. Move Zeroes to End: Move all zeroes in an array to the end while maintaining the order of non-zero elements.
arr = [0,1,0,3,12]
j = 0   # non-zero elements ke liye position
for i in range(len(arr)):
    if arr[i] != 0:
        arr[j], arr[i] = arr[i], arr[j]
        j += 1
print(arr)
