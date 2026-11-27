# Input: arr[] = [100, 200, 300, 400], k = 2
# Output: 700
# Explanation: arr2 + arr3 = 700, which is maximum.
# Input: arr[] = [1, 4, 2, 10, 23, 3, 1, 0, 20], k = 4
# Output: 39
# Explanation: arr1 + arr2 + arr3 + arr4 = 39, which is maximum.
# Input: arr[] = [100, 200, 300, 400], k = 1
# Output: 400
# Explanation: arr3 = 400, which is maximum.

def maxSum(arr, k):
    start = 0
    window_sum = 0
    max_sum = 0
    for i in range(len(arr)):
        window_sum += arr[i] 
        if i - start + 1 == k:
            max_sum = max(window_sum, max_sum)
            window_sum = window_sum - arr[start] 
            start +=1 
    return max_sum


print(maxSum([100, 200, 300, 400], 2))
print(maxSum([1, 4, 2, 10, 23, 3, 1, 0, 20], 4))
print(maxSum([100, 200, 300, 400], 1))
