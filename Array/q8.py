
# 8. Find Pair with Given Sum: Find a pair of elements that adds up to a target sum.
arr = [2, 7, 11, 15]
target = 9
seen = set()
for num in arr:
    complement = target - num 
    if complement in seen:
        print("Pair found:", complement, num)
        break 
    seen.add(num)
