
# 5. Count Frequency of Elements
arr= [7,9,3,4,5,6,1]
freq={}
for ele in arr:
    if ele in freq:
        freq[ele]+=1
    else:
        freq[ele]=1
print(freq)
