
# 2. Find the Maximum & Minimum Element
arr= [7,9,3,4,5,6,1]
max= arr[0]
min=arr[0]
for i in range(len(arr)):
    if arr[i]>max:
        max= arr[i]
    else:
        min= arr[i]
print(max, min)
