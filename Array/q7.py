
# 7. Rotate Array by k Positions: Rotate the array to the right by k positions.
arr= [7,9,3,4,5,6,1]
k = 3
k = k % len(arr)  
arr = arr[-k:] + arr[:-k]
print(arr)
