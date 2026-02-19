
# 6. Check if Array is Sorted
# arr= [7,9,3,4,5,6,1]
arr= [1,2,3,4,5,6]
n= len(arr)
for i in range(n-1):
    if  arr[i] > arr[i+1]:
        print("array is not sorted")
        break
else:
    print("array is sorted")
