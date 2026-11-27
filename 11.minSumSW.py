# Example 1:

# Input: target = 7, nums = [2,3,1,2,4,3]
# Output: 2
# Explanation: The subarray [4,3] has the minimal length under the problem constraint.
# Example 2:

# Input: target = 4, nums = [1,4,4]
# Output: 1
# Example 3:

# Input: target = 11, nums = [1,1,1,1,1,1,1,1]
# Output: 0
import math


def minSum(arr, tar):
    start = 0
    window_sum = 0
    min_lenth = math.inf
    for i in range(len(arr)):
        window_sum += arr[i]
        while window_sum >= tar:
            min_lenth = min(min_lenth, i-start+1)
            window_sum -= arr[start]
            start += 1
    return min_lenth if min_lenth is not math.inf else 0


print(minSum([2, 3, 1, 2, 4, 3], 7))
print(minSum([1, 4, 4], 7))
print(minSum([1, 1, 1, 1, 1, 1, 1, 1], 11))
