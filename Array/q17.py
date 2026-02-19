
# 17. Find the Leader Elements: An element is a leader if it is greater than all elements to its right.
arr = [16, 17, 4, 3, 5, 2]

max_right = arr[-1]
leaders = [max_right]

for i in range(len(arr)-2, -1, -1):
    if arr[i] > max_right:
        max_right = arr[i]
        leaders.append(arr[i])

leaders.reverse()
print(leaders)
