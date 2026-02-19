
# 20. Rotate Array to the Left by k Positions
arr = [1,2,3,4,5,6,7]
k = 2
k = k % len(arr)   # safety
arr = arr[k:] + arr[:k]
print(arr)
