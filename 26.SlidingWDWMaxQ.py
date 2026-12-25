# Example 1:

# Input: nums = [1,3,-1,-3,5,3,6,7], k = 3
# Output: [3,3,5,5,6,7]
# Explanation:
# Window position                Max
# ---------------               -----
# [1  3  -1] -3  5  3  6  7       3
#  1 [3  -1  -3] 5  3  6  7       3
#  1  3 [-1  -3  5] 3  6  7       5
#  1  3  -1 [-3  5  3] 6  7       5
#  1  3  -1  -3 [5  3  6] 7       6
#  1  3  -1  -3  5 [3  6  7]      7
# Example 2:

# Input: nums = [1], k = 1
# Output: [1]

from collections import deque


def maxSlidingWindow(nums, k):
    que = deque()
    ans = list()

    for i in range(len(nums)):
        while que and que[0][1] <= (i-k):
            que.popleft()

        while que and que[-1][0] <= nums[i]:
            que.pop()

        que.append((nums[i], i))

        if i >= k-1:
            ans.append(que[0][0])

    return ans

print(maxSlidingWindow([1, 3, -1, -3, 5, 3, 6, 7], 3)) #output: [3, 3, 5, 5, 6, 7]
print(maxSlidingWindow([1], 1)) #output: [1]
print(maxSlidingWindow([1, 3, 1, 2, 0, 5], 3)) #output: [3, 3, 2, 5]
print(maxSlidingWindow([1, 3, 1, 2, 0, 5], 4)) #output: [3, 3, 5]