# Example 1:

# Input: nums = [1,12,-5,-6,50,3], k = 4
# Output: 12.75000
# Explanation: Maximum average is (12 - 5 - 6 + 50) / 4 = 51 / 4 = 12.75
# Example 2:

# Input: nums = [5], k = 1
# Output: 5.00000

import math

def maxAverage(arr, k):
    start = 0
    wind_sum = 0
    max_sum = - math.inf
    for i in range(len(arr)):
        wind_sum += arr[i]
        if i - start+1 == k:
            max_sum = max(wind_sum, max_sum)
            wind_sum -= arr[start]
            start += 1
    return max_sum/k


print(maxAverage([1, 12, -5, -6, 50, 3], 4))
print(maxAverage([5], 1))
