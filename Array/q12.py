
# 12. Find the Missing Number: Find the missing number in an array of size n containing numbers from 1 to n.
arr = [1,2,4,5]
n = len(arr) + 1   # because ek number missing hai

expected_sum = n * (n + 1) // 2
actual_sum = sum(arr)
missing = expected_sum - actual_sum
print("Missing number:", missing)
